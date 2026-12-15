/* Stop-reason handling simulator. Fully scripted: the same choices always play the same run.
   Replies, tool results and dates are made up for the example. Illustrative, not measured. */
(function () {
  const REPLIES = {
    done: { label: "Finished answer, two blocks",
      note: "Claude writes the answer in two content blocks and finishes (stop reason end_turn)." },
    tool: { label: "Wants two tools run",
      note: "Claude writes a short line, then asks for get_customer and lookup_order (stop reason tool_use)." },
    limit: { label: "Cut off at the output limit",
      note: "Claude runs out of room and stops mid-word (stop reason max_tokens)." },
  };
  const ENDS = {
    first: { label: "First content_block_stop", where: "box-block" },
    msg: { label: "message_stop", where: "box-msg" },
  };
  const READS = { no: { label: "No, never reads it" }, yes: { label: "Yes, reads message_delta" } };
  const RES = { sep: { label: "Separate messages" }, one: { label: "One message, matching ids" } };

  const B1 = "Your order 4471 is at the DHL depot in Leeds.";
  const B2 = "It should arrive on Thursday 30 October.";
  const LINE = "Let me look that up.";
  const CUT = "Your order 4471 is at the DHL depot in Leeds and should arr";
  const FINAL = "Your order 4471 is at the DHL depot in Leeds. It should arrive on Thursday 30 October.";
  const NOTICE = "(The reply was cut off. It is marked as incomplete, not shown as the final answer.)";

  // One log row: [event, what the handler did, kind: "" | "bad" | "good"]
  function play(reply, end, read, res) {
    const L = [];
    const row = (ev, did, kind) => L.push({ ev, did, kind: kind || "" });
    const reasonOf = { done: "end_turn", tool: "tool_use", limit: "max_tokens" }[reply];
    let sees = "", v;

    if (reply === "done") {
      row("content_block_delta, block 1", `Appended “${B1}” to the page.`);
      if (end === "first") {
        row("content_block_stop, block 1", "Treated this as the end of the response and stopped listening.", "bad");
        row("(never reached) block 2, message_delta, message_stop", "The second block and the stop reason were never read.", "bad");
        sees = B1;
        v = ["Breaks silently", "rose", "The handler took the end of one block as the end of the reply. The customer sees half the answer, with no error. The date is missing and nothing says so."];
      } else {
        row("content_block_stop, block 1", "Only closes block 1. Kept listening.");
        row("content_block_delta, block 2", `Appended “${B2}” to the page.`);
        row("message_delta", read === "yes" ? `Read stop_reason: ${reasonOf}. Showed the answer as complete.` : `stop_reason: ${reasonOf}, but the handler ignored it.`);
        row("message_stop", "Terminal event. Response over.", "good");
        sees = B1 + " " + B2;
        v = read === "yes"
          ? ["Best fit", "mint", "Ended on message_stop and read the stop reason. end_turn means finished, so showing the answer is correct."]
          : ["Only usually works", "butter", "The answer is whole here, but only because this reply happened to finish. The handler would show a cut-off reply the same way. Try the cut-off reply."];
      }
    } else if (reply === "limit") {
      row("content_block_delta", `Appended “${CUT}” to the page.`);
      if (end === "first") {
        row("content_block_stop", "Treated this as the end of the response. Never read the stop reason.", "bad");
        row("(never reached) message_delta, message_stop", "stop_reason max_tokens was in message_delta, which was never read.", "bad");
        sees = CUT + "  (shown as the finished answer)";
        v = ["Breaks silently", "rose", "The reply stopped at the output limit, and the handler presented it as complete. Users see a sentence that ends mid-word and no error."];
      } else {
        row("content_block_stop", "Closes the block. Kept listening for the end of the message.");
        row("message_delta", read === "yes" ? "Read stop_reason: max_tokens. The reply was cut off by the output limit." : "stop_reason: max_tokens, but the handler ignored it.", read === "yes" ? "good" : "bad");
        row("message_stop", read === "yes" ? "Terminal event. Flagged the reply as cut off instead of complete." : "Terminal event. Showed the reply as complete.", read === "yes" ? "good" : "bad");
        if (read === "yes") {
          sees = CUT + "\n" + NOTICE;
          v = ["Best fit", "mint", "The handler ended on message_stop, read the stop reason and flagged the cut-off reply instead of showing it as complete. This is the fix named in the guide."];
        } else {
          sees = CUT + "  (shown as the finished answer)";
          v = ["Breaks silently", "rose", "message_stop alone only says the message is over. Without the stop reason, a reply that hit the output limit looks like a finished one."];
        }
      }
    } else { // tool
      row("content_block_delta, block 1", `Appended “${LINE}” to the page.`);
      if (end === "first") {
        row("content_block_stop, block 1", "Treated this as the end of the response. The two tool requests came after it.", "bad");
        row("(never reached) tool blocks, message_delta, message_stop", "Neither tool ran. stop_reason tool_use was never read.", "bad");
        sees = LINE;
        v = ["Breaks silently", "rose", "The customer sees “" + LINE + "” and then nothing. The tool requests were in later blocks, and the handler had already stopped listening."];
      } else {
        row("content_block_stop, block 1", "Only closes block 1. Kept listening.");
        row("content_block_start and stop, blocks 2 and 3", "Collected the get_customer and lookup_order requests, each with its own id.");
        if (read === "no") {
          row("message_delta", "stop_reason: tool_use, but the handler ignored it.", "bad");
          row("message_stop", "Terminal event. Showed the text as the final answer.", "bad");
          sees = LINE;
          v = ["Breaks silently", "rose", "Ending on message_stop is right, but the handler never asked why. tool_use means “run these and send the results”. The chat stalls on “" + LINE + "”."];
        } else {
          row("message_delta", "Read stop_reason: tool_use. Claude wants the tools run.", "good");
          row("message_stop", "Terminal event. Ran both tools.");
          if (res === "sep") {
            row("next request", "Sent two user messages, one tool_result each.", "bad");
            row("API response", "Rejected: an invalid request error about a tool request that has no result.", "bad");
            sees = "Something went wrong. Please try again.";
            v = ["Rejected request", "rose", "The stop reason was read correctly, but the results went back in two messages. All results for one assistant turn must go together in one user message. Retrying later fails the same way."];
          } else {
            row("next request", "Sent one user message holding both tool_result blocks, each with its matching tool_use_id.", "good");
            row("second reply, end_turn", `Streamed “${FINAL}”. Ended on message_stop, read end_turn, showed it as complete.`, "good");
            sees = FINAL;
            v = ["Best fit", "mint", "Every step is right: end on message_stop, read the stop reason, run the tools, send all results in one user message with matching ids."];
          }
        }
      }
    }
    if (reply !== "tool" && res === "sep") {
      v = [v[0], v[1], v[2] + " (This reply has no tool request, so the tool result setting does not matter here.)"];
    }
    if (end === "first" && read === "yes") {
      v = [v[0], v[1], v[2] + " (Reading the stop reason does not help here, because it arrives in message_delta, after the block stop where the handler already quit.)"];
    }
    return { log: L, sees, v };
  }

  function code(end, read, res) {
    const c = ["for event in stream:", '    if event.type == "content_block_delta": show(event.text)'];
    if (read === "yes") c.push('    if event.type == "message_delta": stop_reason = event.stop_reason');
    c.push(end === "first" ? '    if event.type == "content_block_stop": break   # ends on ONE block' : '    if event.type == "message_stop": break        # the real end');
    if (read === "yes") {
      c.push('if stop_reason == "tool_use":');
      c.push(res === "one" ? "    send_one_user_message(run_tools())   # all results, matching ids" : "    for r in run_tools(): send_user_message(r)   # one message each");
      c.push('elif stop_reason == "max_tokens": flag_cut_off()');
      c.push('elif stop_reason == "end_turn": show_as_complete()');
    } else c.push("show_as_complete()   # never asked why it stopped");
    return c.join("\n");
  }

  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;");
  let st = { reply: "done", end: "first", read: "no", res: "sep" }, timer = null;

  function buttons(boxId, items, key) {
    const box = $(boxId);
    box.innerHTML = "";
    Object.entries(items).forEach(([k, v]) => {
      const x = document.createElement("button");
      x.className = "btn" + (k === st[key] ? " on" : "");
      x.textContent = v.label;
      x.onclick = () => { st[key] = k; draw(); };
      box.appendChild(x);
    });
  }

  function draw() {
    buttons("sim-reply", REPLIES, "reply");
    buttons("sim-end", ENDS, "end");
    buttons("sim-read", READS, "read");
    buttons("sim-res", RES, "res");
    $("sim-rnote").textContent = REPLIES[st.reply].note;
    [["box-block", st.end === "first"], ["box-msg", st.end === "msg"], ["box-reason", st.read === "yes"]].forEach(([id, on]) => {
      const r = $(id);
      if (r) r.setAttribute("stroke-width", on ? "4" : "1.5");
    });
    run();
  }

  function run() {
    clearTimeout(timer);
    const o = play(st.reply, st.end, st.read, st.res);
    const log = $("sim-log");
    log.innerHTML = "";
    const els = o.log.map((t, i) => {
      const d = document.createElement("div");
      d.className = "step " + t.kind;
      d.innerHTML = `<b>${i + 1}.</b> <code>${esc(t.ev)}</code>` +
        `<div class="lbl">What your handler did</div><div>${esc(t.did)}</div>`;
      log.appendChild(d);
      return d;
    });
    let i = 0;
    (function step() { if (i < els.length) { els[i++].classList.add("in"); timer = setTimeout(step, 200); } })();
    $("sim-sees").style.whiteSpace = "pre-wrap";
    $("sim-sees").textContent = o.sees;
    $("sim-verdict").className = "box " + o.v[1];
    $("sim-verdict").innerHTML = `<span class="chip ${o.v[1]}">${o.v[0]}</span> ${esc(o.v[2])}`;
    $("sim-code").textContent = code(st.end, st.read, st.res);
  }

  window.StopReasonSim = { play, REPLIES, ENDS, READS, RES };
  if (typeof document !== "undefined") window.addEventListener("DOMContentLoaded", draw);
})();
