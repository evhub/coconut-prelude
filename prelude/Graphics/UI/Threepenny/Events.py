#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x888409d3

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Graphics/UI/Threepenny/Events.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.UI.Threepenny.Events (the threepenny-gui package): what happens to
elements.

    on(UI.click, button, _ => ...)
    typed = await stepper("", UI.valueChange(input))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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




from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Attributes import checked  #11 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Attributes import selection  #11 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import Attr  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import get  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import value  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import domEvent  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import Element  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import EventData  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import runUI  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import unsafeFromJSON  #13 (line in Coconut source)
from prelude.Reactive.Threepenny import Event  #16 (line in Coconut source)
from prelude.Reactive.Threepenny import unsafeMapIO  #16 (line in Coconut source)


def _silent(name: str) -> _coconut.typing.Callable[[Element], Event[Unit]]:  #19 (line in Coconut source)
    return lambda el: domEvent(name, el).__fmap__(const(()))  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_silent)  #19 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)

def _now(attribute: Attr[Element, _coconut_typevar_A_0], event: str) -> _coconut.typing.Callable[[Element], Event[_coconut_typevar_A_0]]:  #23 (line in Coconut source)
    """The value of an attribute of an element, whenever something happens to that."""  #24 (line in Coconut source)
    return lambda el: unsafeMapIO(  #25 (line in Coconut source)
        lambda _: runUI(el.elWindow, get(attribute, el)), domEvent(event, el))  #26 (line in Coconut source)


#: valueChange :: Element -> Event String
#: -- when a user changes what's in an input, what that is then. (Haskell
#: --  listens to keys, and so doesn't see text that's pasted)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_now)  #23 (line in Coconut source)


valueChange: _coconut.typing.Callable[[Element], Event[str]] = _now(value, "input")  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)

#: selectionChange :: Element -> Event (Maybe Int)
#: -- when a user selects something else in a select
selectionChange: _coconut.typing.Callable[[Element], Event[Maybe[int]]] = _now(selection, "change")  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)

#: checkedChange :: Element -> Event Bool
checkedChange: _coconut.typing.Callable[[Element], Event[bool]] = _now(checked, "change")  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)

#: click :: Element -> Event ()
click: _coconut.typing.Callable[[Element], Event[Unit]] = _silent("click")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)

#: hover :: Element -> Event ()
#: -- when the mouse gets to an element
hover: _coconut.typing.Callable[[Element], Event[Unit]] = _silent("mouseenter")  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)

#: leave :: Element -> Event ()
leave: _coconut.typing.Callable[[Element], Event[Unit]] = _silent("mouseleave")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)

#: focus :: Element -> Event ()
focus: _coconut.typing.Callable[[Element], Event[Unit]] = _silent("focus")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)

#: blur :: Element -> Event ()
#: -- when an element doesn't have the focus any more
blur: _coconut.typing.Callable[[Element], Event[Unit]] = _silent("blur")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


def _coordinates(x: EventData) -> (_coconut.typing.Tuple[float, float]):  #60 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[float]  #62 (line in Coconut source)
    _coconut_where_found_0 = unsafeFromJSON(_coconut.Annotated['_coconut.typing.Sequence[float]', _coconut_type_expr_0], x)  #62 (line in Coconut source)


    return (_coconut_where_found_0[0], _coconut_where_found_0[1])  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coordinates)  #60 (line in Coconut source)


def _at_mouse(name: str) -> _coconut.typing.Callable[[Element], Event[(_coconut.typing.Tuple[float, float])]]:  #65 (line in Coconut source)
    return lambda el: domEvent(name, el).__fmap__(_coordinates)  #66 (line in Coconut source)


#: contextmenu :: Element -> Event (Double, Double)
#: -- for a click with the right button, and like the others with where the mouse is in the element
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_mouse)  #65 (line in Coconut source)


contextmenu: _coconut.typing.Callable[[Element], Event[(_coconut.typing.Tuple[float, float])]] = _at_mouse("contextmenu")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)

#: mousemove :: Element -> Event (Double, Double)
mousemove: _coconut.typing.Callable[[Element], Event[(_coconut.typing.Tuple[float, float])]] = _at_mouse("mousemove")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)

#: mousedown :: Element -> Event (Double, Double)
mousedown: _coconut.typing.Callable[[Element], Event[(_coconut.typing.Tuple[float, float])]] = _at_mouse("mousedown")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)

#: mouseup :: Element -> Event (Double, Double)
mouseup: _coconut.typing.Callable[[Element], Event[(_coconut.typing.Tuple[float, float])]] = _at_mouse("mouseup")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


def roundCoordinates(point: (_coconut.typing.Tuple[float, float])) -> (_coconut.typing.Tuple[int, int]):  #83 (line in Coconut source)
    """
    roundCoordinates :: (Double, Double) -> (Int, Int)
    """  #86 (line in Coconut source)
    return (round(point[0]), round(point[1]))  #87 (line in Coconut source)


#: type KeyCode = Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundCoordinates)  #83 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    KeyCode = _coconut.TypeAliasType("KeyCode", 'int')  # type: _coconut.typing.TypeAlias  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    KeyCode = _coconut_type_alias('KeyCode', 'int', _coconut.globals())  #91 (line in Coconut source)



@_coconut_tco  #94 (line in Coconut source)
def keydown(el: Element) -> Event[KeyCode]:  #94 (line in Coconut source)
    """
    keydown :: Element -> Event KeyCode
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(domEvent("keydown", el).__fmap__)(_coconut_partial(unsafeFromJSON, int))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keydown)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def keyup(el: Element) -> Event[KeyCode]:  #101 (line in Coconut source)
    """
    keyup :: Element -> Event KeyCode
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(domEvent("keyup", el).__fmap__)(_coconut_partial(unsafeFromJSON, int))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyup)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def keypress(el: Element) -> Event[str]:  #108 (line in Coconut source)
    """
    keypress :: Element -> Event Char
    """  #111 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #112 (line in Coconut source)
    return _coconut_tail_call_of(domEvent("keypress", el).__fmap__)(lambda x: chr(int(unsafeFromJSON(_coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_1], x)[0])))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keypress)  #108 (line in Coconut source)


__all__ = [  #115 (line in Coconut source)
    "valueChange",  #116 (line in Coconut source)
    "selectionChange",  #117 (line in Coconut source)
    "checkedChange",  #118 (line in Coconut source)
    "click",  #119 (line in Coconut source)
    "hover",  #120 (line in Coconut source)
    "leave",  #121 (line in Coconut source)
    "focus",  #122 (line in Coconut source)
    "blur",  #123 (line in Coconut source)
    "contextmenu",  #124 (line in Coconut source)
    "mousemove",  #125 (line in Coconut source)
    "mousedown",  #126 (line in Coconut source)
    "mouseup",  #127 (line in Coconut source)
    "roundCoordinates",  #128 (line in Coconut source)
    "KeyCode",  #129 (line in Coconut source)
    "keydown",  #130 (line in Coconut source)
    "keyup",  #131 (line in Coconut source)
    "keypress"]  #132 (line in Coconut source)
