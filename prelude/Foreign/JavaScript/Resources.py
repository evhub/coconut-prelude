#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x49b229f4

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Foreign/JavaScript/Resources.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Foreign.JavaScript.Resources (the threepenny-gui package): what a browser gets
first, which connects to the server and does what it says.

It has a $ function of its own, with the parts of jQuery that are used here and
by most programs: $(element) or $(selector), and html, text, val, attr, prop,
css, append, prepend, detach, remove, empty, contents, find, parent, children,
addClass, removeClass, toggleClass, hasClass, show, hide, on, off, trigger,
click, focus, blur, scrollTop, offset, animate, and each. A page that loads
jQuery itself (see jsCustomHTML) uses that instead.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------




#: jsDriverCode :: Text
jsDriverCode: str = r"""// Selecting and changing elements, if there's no jQuery on the page.
(function () {
  if (window.$) { return; }

  function nodesOf(what) {
    if (what === undefined || what === null) { return []; }
    if (what instanceof Query) { return what.nodes; }
    if (typeof what === 'string') {
      if (/^\s*</.test(what)) {
        var template = document.createElement('template');
        template.innerHTML = what.trim();
        return Array.from(template.content.childNodes);
      }
      return Array.from(document.querySelectorAll(what));
    }
    if (what.nodeType || what === window) { return [what]; }
    return Array.from(what);
  }

  function Query(what) {
    this.nodes = nodesOf(what);
    this.length = this.nodes.length;
    for (var i = 0; i < this.length; i++) { this[i] = this.nodes[i]; }
  }

  var $ = function (what) { return new Query(what); };
  $.fn = Query.prototype;

  $.fn.each = function (func) {
    this.nodes.forEach(function (node, i) { func.call(node, i, node); });
    return this;
  };
  $.fn.get = function (i) { return i === undefined ? this.nodes : this.nodes[i]; };

  // What gives the first element's value, or sets that of all of them:
  function accessor(get, set) {
    return function (value) {
      if (value === undefined) { return this.length ? get(this.nodes[0]) : undefined; }
      return this.each(function () { set(this, value); });
    };
  }
  function namedAccessor(get, set) {
    return function (name, value) {
      if (typeof name === 'object') {
        for (var key in name) { this.each(function () { set(this, key, name[key]); }); }
        return this;
      }
      if (value === undefined) { return this.length ? get(this.nodes[0], name) : undefined; }
      return this.each(function () { set(this, name, value); });
    };
  }

  $.fn.html = accessor(
    function (el) { return el.innerHTML; },
    function (el, x) { el.innerHTML = x; });
  $.fn.text = accessor(
    function (el) { return el.textContent; },
    function (el, x) { el.textContent = x; });
  $.fn.val = accessor(
    function (el) { return el.value; },
    function (el, x) { el.value = x; });
  $.fn.scrollTop = accessor(
    function (el) { return el.scrollTop; },
    function (el, x) { el.scrollTop = x; });
  $.fn.attr = namedAccessor(
    function (el, name) { var x = el.getAttribute(name); return x === null ? undefined : x; },
    function (el, name, x) {
      if (x === null) { el.removeAttribute(name); } else { el.setAttribute(name, x); }
    });
  $.fn.prop = namedAccessor(
    function (el, name) { return el[name]; },
    function (el, name, x) { el[name] = x; });
  $.fn.css = namedAccessor(
    function (el, name) { return window.getComputedStyle(el).getPropertyValue(name); },
    function (el, name, x) { el.style.setProperty(name, x); });

  function eachNode(func) {
    return function () {
      var args = arguments;
      return this.each(function () { func.apply(this, args); });
    };
  }
  $.fn.append = eachNode(function (what) {
    var el = this;
    nodesOf(typeof what === 'string' && !/^\s*</.test(what) ? document.createTextNode(what) : what)
      .forEach(function (node) { el.appendChild(node); });
  });
  $.fn.prepend = eachNode(function (what) {
    var el = this, first = el.firstChild;
    nodesOf(what).forEach(function (node) { el.insertBefore(node, first); });
  });
  $.fn.detach = $.fn.remove = eachNode(function () {
    if (this.parentNode) { this.parentNode.removeChild(this); }
  });
  $.fn.empty = eachNode(function () { this.textContent = ''; });
  $.fn.show = eachNode(function () { this.style.display = ''; });
  $.fn.hide = eachNode(function () { this.style.display = 'none'; });
  function changeClasses(change) {
    return eachNode(function (names) {
      var el = this;
      names.split(/\s+/).filter(Boolean).forEach(function (name) { el.classList[change](name); });
    });
  }
  $.fn.addClass = changeClasses('add');
  $.fn.removeClass = changeClasses('remove');
  $.fn.toggleClass = changeClasses('toggle');
  $.fn.hasClass = function (name) {
    return this.nodes.some(function (el) { return el.classList.contains(name); });
  };

  function gather(func) {
    return function (what) {
      var found = [];
      this.each(function () {
        Array.from(func(this, what)).forEach(function (node) {
          if (node && found.indexOf(node) < 0) { found.push(node); }
        });
      });
      return $(found);
    };
  }
  $.fn.contents = gather(function (el) { return el.childNodes; });
  $.fn.children = gather(function (el) { return el.children; });
  $.fn.parent = gather(function (el) { return [el.parentNode]; });
  $.fn.find = gather(function (el, selector) { return el.querySelectorAll(selector); });

  $.fn.on = eachNode(function (names, handler) {
    var el = this;
    names.split(/\s+/).forEach(function (name) {
      el.addEventListener(name, function (e) {
        if (handler.call(el, e) === false) { e.preventDefault(); e.stopPropagation(); }
      });
    });
  });
  $.fn.trigger = eachNode(function (name) {
    if (typeof this[name] === 'function') { this[name](); }
    else { this.dispatchEvent(new Event(name, { bubbles: true })); }
  });
  ['click', 'focus', 'blur', 'change', 'keydown', 'keyup', 'keypress'].forEach(function (name) {
    $.fn[name] = function (handler) {
      return handler ? this.on(name, handler) : this.trigger(name);
    };
  });
  $.fn.offset = function () {
    if (!this.length) { return undefined; }
    var box = this.nodes[0].getBoundingClientRect();
    return { top: box.top + window.pageYOffset, left: box.left + window.pageXOffset };
  };

  // Changes styles that are numbers gradually.
  $.fn.animate = function (styles, duration, easing, complete) {
    var ease = easing === 'linear'
      ? function (t) { return t; }
      : function (t) { return 0.5 - Math.cos(t * Math.PI) / 2; };
    return this.each(function () {
      var el = this, now = window.getComputedStyle(el), begin = window.performance.now();
      var steps = Object.keys(styles).map(function (name) {
        var from = parseFloat(now.getPropertyValue(name)) || 0;
        var unit = name === 'opacity' ? '' : (String(styles[name]).replace(/^[-+.\de]+/, '') || 'px');
        return function (t) {
          el.style.setProperty(name, from + (parseFloat(styles[name]) - from) * t + unit);
        };
      });
      (function step() {
        var t = duration > 0 ? Math.min((window.performance.now() - begin) / duration, 1) : 1;
        steps.forEach(function (set) { set(ease(t)); });
        if (t < 1) { window.setTimeout(step, 13); } else if (complete) { complete.call(el); }
      })();
    });
  };

  window.$ = $;
})();

window.Haskell = {};

// Logging, which Haskell.log.enable(true) turns on for this tab.
Haskell.log = function () {
  if (window.sessionStorage.getItem('Haskell.log.enabled') === 'true') {
    window.console.log.apply(window.console, arguments);
  }
};
Haskell.log.enable = function (bool) {
  window.sessionStorage.setItem('Haskell.log.enabled', String(bool));
};
Haskell.performance = (function () {
  var last = 0, now = 0;
  return {
    now: function () { last = now; now = window.performance.now(); return now; },
    diff: function () { return now - last; }
  };
})();

// A connection to the server, over which both sides send JSON.
Haskell.createWebSocket = function (url0, receive) {
  var reloadOnDisconnect = false;
  var url = new URL('websocket/', url0);
  url.protocol = url.protocol === 'https:' ? 'wss:' : 'ws:';
  var ws = new WebSocket(url);

  window.addEventListener('pagehide', function () { ws.close(); });

  // Messages now and then keep the connection from being closed for doing nothing.
  var ping = function () {
    if (ws.readyState === WebSocket.OPEN) {
      ws.send('ping');
      window.setTimeout(ping, 2000);
    }
  };

  ws.onmessage = function (msg) {
    if (msg.data !== 'pong') { receive(JSON.parse(msg.data)); }
  };
  ws.onopen = ping;
  ws.onclose = function (e) {
    Haskell.log('WebSocket closed: %o', e);
    if (reloadOnDisconnect) { window.location.reload(); }
  };
  ws.onerror = function (e) { Haskell.log('WebSocket error: %o', e); };

  return {
    send: function (json) {
      if (ws.readyState === WebSocket.OPEN) { ws.send(JSON.stringify(json)); }
    },
    close: function () { ws.send('quit'); },
    setReloadOnDisconnect: function (bool) { reloadOnDisconnect = bool; }
  };
};

// Doing what the server says, and telling it about events.
Haskell.initFFI = function (url) {
  // (what the server sends can use this name too)
  var connection = Haskell.createWebSocket(url || window.location.href.replace(/[?#].*/, ''), receive);

  function receive(msg) {
    Haskell.log('Server message: %o', msg);
    switch (msg.tag) {
      case 'RunEval':
        try { eval(msg.contents); } catch (err) { connection.close(); throw err; }
        break;
      case 'CallEval':
        var reply;
        try {
          var result = eval(msg.contents);
          reply = { tag: 'Result', contents: result === undefined ? null : result };
        } catch (err) {
          reply = { tag: 'Exception', contents: String(err) };
        }
        connection.send(reply);
        break;
      case 'Debug':
        Haskell.log('Server debug: %o', msg.contents);
        break;
      case 'Timestamp':
        Haskell.log('Timestamp: %f ms', Haskell.performance.now());
        Haskell.log('Elapsed since last timestamp: %f ms', Haskell.performance.diff());
        break;
    }
  }

  // A function that runs one of the server's. args is code for an array made from the arguments.
  Haskell.newEvent = function (name, args) {
    return function () {
      connection.send({
        tag: 'Event',
        name: name,
        arguments: args ? eval(args) : Array.prototype.slice.call(arguments)
      });
    };
  };

  // Objects that the server has a pointer to, by the pointer's coupon. Each has at most one.
  var stablePtrs = {}, counter = 0;

  Haskell.imposeStablePtr = function (object, ptr) {
    object.stablePtr = ptr;
    stablePtrs[ptr] = object;
  };
  Haskell.getStablePtr = function (object) {
    if (!object.stablePtr) { Haskell.imposeStablePtr(object, 'js-' + counter++); }
    return object.stablePtr;
  };
  Haskell.deRefStablePtr = function (ptr) { return stablePtrs[ptr]; };
  Haskell.freeStablePtr = function (ptr) {
    if (stablePtrs[ptr]) {
      delete stablePtrs[ptr].stablePtr;
      delete stablePtrs[ptr];
    }
  };
};

Haskell.map = function (func, array) {
  return Array.from(array, function (x) { return func(x); });
};

// What a handler gets depends on the kind of event.
Haskell.on = function (el, name, func) {
  if (name === 'livechange') {
    $(el).livechange(300, function () { func([$(el).val()]); });
  } else if (name === 'sendvalue') {
    $(el).sendvalue(function (x) { func(String(x)); });
  } else if (/^(drag|dragstart|dragenter|dragover|dragleave|dragend|drop)$/.test(name)) {
    $(el).on(name, function (e) {
      var data = (e.originalEvent || e).dataTransfer;
      func(data ? [data.getData('dragData')] : []);
    });
  } else if (/^(contextmenu|mousemove|mousedown|mouseup)$/.test(name)) {
    $(el).on(name, function (e) {
      var offset = $(el).offset();
      func([e.pageX - offset.left, e.pageY - offset.top]);
    });
  } else if (name === 'keydown' || name === 'keyup') {
    $(el).on(name, function (e) { func(e.keyCode); });
  } else {
    $(el).on(name, function (e) { func(e.which ? [String(e.which)] : e.detail || []); });
  }
};

$.fn.sendvalue = function (trigger) {
  return this.each(function () {
    var el = this;
    $(el).on('keydown', function (e) {
      if (e.which === 13) { trigger.call(el, $(el).val()); return false; }
      return true;
    });
  });
};

$.fn.livechange = function (ms, trigger) {
  return this.each(function () {
    var el = this, last = $(el).val();
    window.setInterval(function () {
      var now = $(el).val();
      if (now !== last) { last = now; trigger.call(el); }
    }, ms);
  });
};

window.jquery_scrollToBottom = function (el) { $(el).scrollTop(el.scrollHeight); };

CanvasRenderingContext2D.prototype.clear = CanvasRenderingContext2D.prototype.clear || function () {
  this.save();
  this.setTransform(1, 0, 0, 1, 0, 0);
  this.clearRect(0, 0, this.canvas.width, this.canvas.height);
  this.restore();
};
"""  #361 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #361 (line in Coconut source)


#: cssDriverCode :: Text
cssDriverCode: str = """.table { display: table; }
.table-row { display: table-row; }
.table-cell { display: table-cell; }
"""  #368 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #368 (line in Coconut source)


#: defaultHtmlFile :: Text
defaultHtmlFile: str = """<!doctype html>
<html>
<head>
  <meta charset="UTF-8">
  <title></title>
  <link rel="stylesheet" type="text/css" href="haskell.css"/>
  <script src="haskell.js"></script>
  <script>Haskell.initFFI();</script>
</head>
<body>
  <noscript>Please enable JavaScript.</noscript>
</body>
</html>
"""  #385 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #385 (line in Coconut source)


__all__ = [  #388 (line in Coconut source)
    "jsDriverCode",  #389 (line in Coconut source)
    "cssDriverCode",  #390 (line in Coconut source)
    "defaultHtmlFile"]  #391 (line in Coconut source)
