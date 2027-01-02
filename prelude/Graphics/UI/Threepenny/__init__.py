#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa855657

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Graphics/UI/Threepenny/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.UI.Threepenny (the threepenny-gui package): user interfaces that a
browser shows, written like any other: elements are values here, and handlers
run here, so there's no JavaScript to write.

    from prelude import *
    import prelude.Graphics.UI.Threepenny as UI
    from prelude.Graphics.UI.Threepenny.Core import (
        defaultConfig, getBody, on, operator +>, set, startGUI, text, title,
    )

    @do
    async def setup(window: UI.Window) -> UI.UI[Unit]:
        await set(title, "Hello", window)
        button = await (UI.button |> set$(text, "Click me!"))
        await (getBody(window) +> [button])
        return on(UI.click, button, _ => set(text, "I have been clicked!", button))

    startGUI(defaultConfig, setup)      # at http://127.0.0.1:8023

UI.button is an action that makes a new button, and set changes an attribute of
one: it can go into a pipe, where Haskell has its operator #. Similarly, x +> [y, z]
adds elements to x (Haskell's #+), and x |. "name" gives it a CSS class (#.). Each of
them takes an action that makes an element, as well as an element, so Haskell's
element button is just button here.

For more than a few handlers, there are events and behaviors, from
Reactive.Threepenny: behaviors are values that change, and sink keeps an attribute
the same as one.

    dollars = await stepper("0", UI.valueChange(dollar))
    await sink(value, dollars.__fmap__(convert), euro)

Each window that opens the page gets elements of its own, for as long as it's
open. By default, only programs on this computer can connect. Be careful with
opening it up to others: what it does, they can do.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import prelude.Graphics.UI.Threepenny.Attributes as _Attributes  #39 (line in Coconut source)
import prelude.Graphics.UI.Threepenny.Canvas as _Canvas  #40 (line in Coconut source)
import prelude.Graphics.UI.Threepenny.Core as _Core  #41 (line in Coconut source)
import prelude.Graphics.UI.Threepenny.DragNDrop as _DragNDrop  #42 (line in Coconut source)
import prelude.Graphics.UI.Threepenny.Elements as _Elements  #43 (line in Coconut source)
import prelude.Graphics.UI.Threepenny.Events as _Events  #44 (line in Coconut source)
import prelude.Graphics.UI.Threepenny.JQuery as _JQuery  #45 (line in Coconut source)
import prelude.Graphics.UI.Threepenny.Timer as _Timer  #46 (line in Coconut source)
import prelude.Graphics.UI.Threepenny.Widgets as _Widgets  #47 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.UI.Threepenny.Attributes")  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Attributes import *  # NOQA (re-exported)  #48 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #48 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.UI.Threepenny.Canvas")  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Canvas import *  # NOQA (re-exported)  #49 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #49 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.UI.Threepenny.Core")  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import *  # NOQA (re-exported)  #50 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #50 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.UI.Threepenny.DragNDrop")  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.DragNDrop import *  # NOQA (re-exported)  #51 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #51 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.UI.Threepenny.Elements")  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Elements import *  # NOQA (re-exported)  #52 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #52 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.UI.Threepenny.Events")  # NOQA (re-exported)  #53 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Events import *  # NOQA (re-exported)  #53 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (re-exported)  #53 (line in Coconut source)
_coconut_star_import_6 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.UI.Threepenny.JQuery")  # NOQA (re-exported)  #54 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.JQuery import *  # NOQA (re-exported)  #54 (line in Coconut source)
_coconut_star_import_6.finish()  # NOQA (re-exported)  #54 (line in Coconut source)
_coconut_star_import_7 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.UI.Threepenny.Timer")  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Timer import *  # NOQA (re-exported)  #55 (line in Coconut source)
_coconut_star_import_7.finish()  # NOQA (re-exported)  #55 (line in Coconut source)
_coconut_star_import_8 = _coconut_star_import(_coconut.globals(), "prelude.Graphics.UI.Threepenny.Widgets")  # NOQA (re-exported)  #56 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Widgets import *  # NOQA (re-exported)  #56 (line in Coconut source)
_coconut_star_import_8.finish()  # NOQA (re-exported)  #56 (line in Coconut source)

__all__ = []  #58 (line in Coconut source)
__all__.extend(_Attributes.__all__)  # NOQA (re-exported; pyright reads this form)  #59 (line in Coconut source)
__all__.extend(_Canvas.__all__)  # NOQA (re-exported; pyright reads this form)  #60 (line in Coconut source)
__all__.extend(_Core.__all__)  # NOQA (re-exported; pyright reads this form)  #61 (line in Coconut source)
__all__.extend(_DragNDrop.__all__)  # NOQA (re-exported; pyright reads this form)  #62 (line in Coconut source)
__all__.extend(_Elements.__all__)  # NOQA (re-exported; pyright reads this form)  #63 (line in Coconut source)
__all__.extend(_Events.__all__)  # NOQA (re-exported; pyright reads this form)  #64 (line in Coconut source)
__all__.extend(_JQuery.__all__)  # NOQA (re-exported; pyright reads this form)  #65 (line in Coconut source)
__all__.extend(_Timer.__all__)  # NOQA (re-exported; pyright reads this form)  #66 (line in Coconut source)
__all__.extend(_Widgets.__all__)  # NOQA (re-exported; pyright reads this form)  #67 (line in Coconut source)
