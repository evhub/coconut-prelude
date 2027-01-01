#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x455328d9

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Graphics/UI/Threepenny/JQuery.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.UI.Threepenny.JQuery (the threepenny-gui package): animations, and
other things that jQuery is good for.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Enum  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Foreign.JavaScript import ffi  #11 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import domEvent  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import Element  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import ffiExport  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import runFunction  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import UI  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import unsafeFromJSON  #12 (line in Coconut source)
from prelude.Reactive.Threepenny import Event  #15 (line in Coconut source)


@deriving(Enum)  #18 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Easing'))  #19 (line in Coconut source)
class _coconut_union_Easing(_coconut.union_base):  #19 (line in Coconut source)
    """
    data Easing = Swing | Linear
    -- whether an animation starts and ends slowly
    """  #23 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Swing], _coconut.typing.Type[Linear]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Easing]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('Swing', 'Linear')  #19 (line in Coconut source)

    @staticmethod  #27 (line in Coconut source)
    def __def__() -> Easing:  #28 (line in Coconut source)
        return Linear()  #28 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #19 (line in Coconut source)
class Swing(_coconut_union_Easing, _coconut.collections.namedtuple("Swing", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class Linear(_coconut_union_Easing, _coconut.collections.namedtuple("Linear", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    Easing: _coconut.typing.TypeAlias = Swing | Linear  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_Easing.__union_variants__ = (Swing, Linear)  #19 (line in Coconut source)
    _coconut_union_Easing.__union__ = _coconut_union_Easing  #19 (line in Coconut source)
    Easing = _coconut_union_Easing  #19 (line in Coconut source)

@_coconut_tco  #31 (line in Coconut source)
def _fade_to(  #31 (line in Coconut source)
    opacity: int,  #32 (line in Coconut source)
    el: Element,  #33 (line in Coconut source)
    duration: int,  #34 (line in Coconut source)
    easing: Easing,  #35 (line in Coconut source)
    complete: IO[T.Any]  #36 (line in Coconut source)
    ) -> UI[Unit]:  #37 (line in Coconut source)
    return _coconut_tail_call_of(ffiExport(complete).__bind__)(lambda callback: runFunction(ffi(  #37 (line in Coconut source)
        "$(%1).animate({opacity: %2}, %3, %4, %5)",  #38 (line in Coconut source)
        el, opacity, duration, type(easing).__name__.lower(), callback)))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fade_to)  #31 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def fadeIn(  #43 (line in Coconut source)
    el: Element,  #44 (line in Coconut source)
    duration: int,  #45 (line in Coconut source)
    easing: Easing,  #46 (line in Coconut source)
    complete: IO[T.Any]  #47 (line in Coconut source)
    ) -> UI[Unit]:  #48 (line in Coconut source)
    """
    fadeIn :: Element -> Int -> Easing -> IO () -> UI ()
    -- make an element visible, in so many milliseconds, and then do complete
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(_fade_to)(1, el, duration, easing, complete)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fadeIn)  #43 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def fadeOut(  #56 (line in Coconut source)
    el: Element,  #57 (line in Coconut source)
    duration: int,  #58 (line in Coconut source)
    easing: Easing,  #59 (line in Coconut source)
    complete: IO[T.Any]  #60 (line in Coconut source)
    ) -> UI[Unit]:  #61 (line in Coconut source)
    """
    fadeOut :: Element -> Int -> Easing -> IO () -> UI ()
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(_fade_to)(0, el, duration, easing, complete)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fadeOut)  #56 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def sendValue(el: Element) -> Event[str]:  #68 (line in Coconut source)
    """
    sendValue :: Element -> Event String
    -- what's in an input, when someone presses Enter there
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(domEvent("sendvalue", el).__fmap__)(_coconut_partial(unsafeFromJSON, str))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendValue)  #68 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def setFocus(el: Element) -> UI[Unit]:  #76 (line in Coconut source)
    """
    setFocus :: Element -> UI ()
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(ffi("$(%1).focus()", el))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFocus)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def scrollToBottom(el: Element) -> UI[Unit]:  #83 (line in Coconut source)
    """
    scrollToBottom :: Element -> UI ()
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(ffi("jquery_scrollToBottom(%1)", el))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrollToBottom)  #83 (line in Coconut source)


__all__ = [  #90 (line in Coconut source)
    "Easing",  #91 (line in Coconut source)
    "Swing",  #92 (line in Coconut source)
    "Linear",  #93 (line in Coconut source)
    "fadeIn",  #94 (line in Coconut source)
    "fadeOut",  #95 (line in Coconut source)
    "sendValue",  #96 (line in Coconut source)
    "setFocus",  #97 (line in Coconut source)
    "scrollToBottom"]  #98 (line in Coconut source)
