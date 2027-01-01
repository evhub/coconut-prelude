#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbe5bef17

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Graphics/Gloss/Data/ViewState.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Gloss.Data.ViewState (the gloss package): moving, turning, and scaling
what a window shows by the mouse and keys, as display does.

A program for play can do so too, if it has a ViewState in its world, which
updateViewStateWithEvent changes:

    handle = (event, w) => w._replace(view=updateViewStateWithEvent(event, w.view))
    draw = w => applyViewPortToPicture(w.view.viewStateViewPort, picture_of(w))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import alt  #14 (line in Coconut source)
from prelude.base.deriving import deriving  #15 (line in Coconut source)
from prelude.base.deriving import Ord  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #17 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Point import Point  #18 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Vector import mulSV  #19 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Vector import rotateV  #19 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Vector import subV  #19 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Vector import Vector  #19 (line in Coconut source)
from prelude.Graphics.Gloss.Data.ViewPort import ViewPort  #20 (line in Coconut source)
from prelude.Graphics.Gloss.Data.ViewPort import viewPortInit  #20 (line in Coconut source)
from prelude.Graphics.Gloss.Geometry.Angle import degToRad  #21 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import Char  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import Down  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import Event  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import EventKey  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import EventMotion  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import EventResize  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import Key  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import KeyDown  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import KeyEnd  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import KeyHome  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import KeyLeft  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import KeyPageDown  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import KeyPageUp  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import KeyRight  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import KeyUp  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import LeftButton  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import Modifiers  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import Mouse  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import RightButton  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import Special  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import Up  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import WheelDown  #22 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Event import WheelUp  #22 (line in Coconut source)


@deriving(Ord)  #49 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Command'))  #50 (line in Coconut source)
class _coconut_union_Command(_coconut.union_base):  #50 (line in Coconut source)
    """
    data Command = CRestore | CTranslate | CRotate | CScale | CBumpZoomOut | CBumpZoomIn | CBumpLeft | CBumpRight | CBumpUp | CBumpDown | CBumpClockwise | CBumpCClockwise
    """  #53 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CRestore], _coconut.typing.Type[CTranslate], _coconut.typing.Type[CRotate], _coconut.typing.Type[CScale], _coconut.typing.Type[CBumpZoomOut], _coconut.typing.Type[CBumpZoomIn], _coconut.typing.Type[CBumpLeft], _coconut.typing.Type[CBumpRight], _coconut.typing.Type[CBumpUp], _coconut.typing.Type[CBumpDown], _coconut.typing.Type[CBumpClockwise], _coconut.typing.Type[CBumpCClockwise]], ...]]'  #50 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Command]]'  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        _coconut_union_variants = ('CRestore', 'CTranslate', 'CRotate', 'CScale', 'CBumpZoomOut', 'CBumpZoomIn', 'CBumpLeft', 'CBumpRight', 'CBumpUp', 'CBumpDown', 'CBumpClockwise', 'CBumpCClockwise')  #50 (line in Coconut source)
class CRestore(_coconut_union_Command, _coconut.collections.namedtuple("CRestore", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class CTranslate(_coconut_union_Command, _coconut.collections.namedtuple("CTranslate", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class CRotate(_coconut_union_Command, _coconut.collections.namedtuple("CRotate", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class CScale(_coconut_union_Command, _coconut.collections.namedtuple("CScale", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class CBumpZoomOut(_coconut_union_Command, _coconut.collections.namedtuple("CBumpZoomOut", ()), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ()  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

class CBumpZoomIn(_coconut_union_Command, _coconut.collections.namedtuple("CBumpZoomIn", ()), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

class CBumpLeft(_coconut_union_Command, _coconut.collections.namedtuple("CBumpLeft", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

class CBumpRight(_coconut_union_Command, _coconut.collections.namedtuple("CBumpRight", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

class CBumpUp(_coconut_union_Command, _coconut.collections.namedtuple("CBumpUp", ()), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

class CBumpDown(_coconut_union_Command, _coconut.collections.namedtuple("CBumpDown", ()), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

class CBumpClockwise(_coconut_union_Command, _coconut.collections.namedtuple("CBumpClockwise", ()), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ()  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

class CBumpCClockwise(_coconut_union_Command, _coconut.collections.namedtuple("CBumpCClockwise", ()), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ()  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)



#: type CommandConfig = [(Command, [(Key, Maybe Modifiers)])]
#: -- what keys and buttons do; with Nothing, whatever else is pressed
if TYPE_CHECKING:  #50 (line in Coconut source)
    Command: _coconut.typing.TypeAlias = CRestore | CTranslate | CRotate | CScale | CBumpZoomOut | CBumpZoomIn | CBumpLeft | CBumpRight | CBumpUp | CBumpDown | CBumpClockwise | CBumpCClockwise  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_Command.__union_variants__ = (CRestore, CTranslate, CRotate, CScale, CBumpZoomOut, CBumpZoomIn, CBumpLeft, CBumpRight, CBumpUp, CBumpDown, CBumpClockwise, CBumpCClockwise)  #50 (line in Coconut source)
    _coconut_union_Command.__union__ = _coconut_union_Command  #50 (line in Coconut source)
    Command = _coconut_union_Command  #50 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    CommandConfig = _coconut.TypeAliasType("CommandConfig", 'T.Mapping[Command, _coconut.typing.Sequence[(_coconut.typing.Tuple[Key, Maybe[Modifiers]])]]')  # type: _coconut.typing.TypeAlias  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    CommandConfig = _coconut_type_alias('CommandConfig', 'T.Mapping[Command, _coconut.typing.Sequence[(_coconut.typing.Tuple[Key, Maybe[Modifiers]])]]', _coconut.globals())  #70 (line in Coconut source)


#: defaultCommandConfig :: CommandConfig
#: -- drag to move, with control (or the right button) to scale, and with alt
#: --  to rotate; the wheel, arrows, page up and down, home, and end; and r to
#: --  go back to the start
defaultCommandConfig: CommandConfig = frozendict({  #76 (line in Coconut source)
    CRestore(): [(Char("r"), nothing),],  #77 (line in Coconut source)
    CTranslate(): [(Mouse(LeftButton()), Just(Modifiers())),],  #78 (line in Coconut source)
    CScale(): [  #79 (line in Coconut source)
        (Mouse(LeftButton()), Just(Modifiers(ctrl=Down()))),  #80 (line in Coconut source)
        (Mouse(RightButton()), Just(Modifiers()))],  #81 (line in Coconut source)
    CRotate(): [  #83 (line in Coconut source)
        (Mouse(LeftButton()), Just(Modifiers(alt=Down()))),  #84 (line in Coconut source)
        (Mouse(RightButton()), Just(Modifiers(ctrl=Down())))],  #85 (line in Coconut source)
    CBumpZoomOut(): [(Mouse(WheelDown()), nothing), (Special(KeyPageDown()), nothing)],  #87 (line in Coconut source)
    CBumpZoomIn(): [(Mouse(WheelUp()), nothing), (Special(KeyPageUp()), nothing)],  #88 (line in Coconut source)
    CBumpLeft(): [(Special(KeyLeft()), nothing),],  #89 (line in Coconut source)
    CBumpRight(): [(Special(KeyRight()), nothing),],  #90 (line in Coconut source)
    CBumpUp(): [(Special(KeyUp()), nothing),],  #91 (line in Coconut source)
    CBumpDown(): [(Special(KeyDown()), nothing),],  #92 (line in Coconut source)
    CBumpClockwise(): [(Special(KeyHome()), nothing),],  #93 (line in Coconut source)
    CBumpCClockwise(): [(Special(KeyEnd()), nothing),]})  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


class ViewState(_coconut.NamedTuple("ViewState", [("viewStateCommands", 'CommandConfig'), ("viewStateScaleStep", 'float'), ("viewStateRotateFactor", 'float'), ("viewStateScaleFactor", 'float'), ("viewStateTranslateMark", 'Maybe[Point]'), ("viewStateRotateMark", 'Maybe[Point]'), ("viewStateScaleMark", 'Maybe[Point]'), ("viewStateViewPort", 'ViewPort')])):  #98 (line in Coconut source)
    """
    data ViewState
    -- what the keys do; how much a step of the wheel scales, how many degrees
    --  a pixel turns, and how much a pixel scales; where a drag that's going on
    --  was last, for each kind of them; and the view that results
    """  #113 (line in Coconut source)


    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('viewStateCommands', 'viewStateScaleStep', 'viewStateRotateFactor', 'viewStateScaleFactor', 'viewStateTranslateMark', 'viewStateRotateMark', 'viewStateScaleMark', 'viewStateViewPort')  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        viewStateCommands: CommandConfig  #98 (line in Coconut source)
        viewStateScaleStep: float  #98 (line in Coconut source)
        viewStateRotateFactor: float  #98 (line in Coconut source)
        viewStateScaleFactor: float  #98 (line in Coconut source)
        viewStateTranslateMark: Maybe[Point]  #98 (line in Coconut source)
        viewStateRotateMark: Maybe[Point]  #98 (line in Coconut source)
        viewStateScaleMark: Maybe[Point]  #98 (line in Coconut source)
        viewStateViewPort: ViewPort  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (viewStateCommands, viewStateScaleStep, viewStateRotateFactor, viewStateScaleFactor, viewStateTranslateMark, viewStateRotateMark, viewStateScaleMark, viewStateViewPort,) = _coconut.data_field_getters(8)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    def __new__(cls,  #98 (line in Coconut source)
        viewStateCommands: CommandConfig,  #99 (line in Coconut source)
        viewStateScaleStep: float=0.85,  #100 (line in Coconut source)
        viewStateRotateFactor: float=0.6,  #101 (line in Coconut source)
        viewStateScaleFactor: float=0.01,  #102 (line in Coconut source)
        viewStateTranslateMark: Maybe[Point]=nothing,  #103 (line in Coconut source)
        viewStateRotateMark: Maybe[Point]=nothing,  #104 (line in Coconut source)
        viewStateScaleMark: Maybe[Point]=nothing,  #105 (line in Coconut source)
        viewStateViewPort: ViewPort=viewPortInit):  #106 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (viewStateCommands, viewStateScaleStep, viewStateRotateFactor, viewStateScaleFactor, viewStateTranslateMark, viewStateRotateMark, viewStateScaleMark, viewStateViewPort))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6]}  #98 (line in Coconut source)
        _field_defaults = {"viewStateScaleStep": __new__.__defaults__[0], "viewStateRotateFactor": __new__.__defaults__[1], "viewStateScaleFactor": __new__.__defaults__[2], "viewStateTranslateMark": __new__.__defaults__[3], "viewStateRotateMark": __new__.__defaults__[4], "viewStateScaleMark": __new__.__defaults__[5], "viewStateViewPort": __new__.__defaults__[6]}  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('viewStateCommands', 'viewStateScaleStep', 'viewStateRotateFactor', 'viewStateScaleFactor', 'viewStateTranslateMark', 'viewStateRotateMark', 'viewStateScaleMark', 'viewStateViewPort'))  #98 (line in Coconut source)

def viewStateInitWithConfig(config: CommandConfig) -> ViewState:  #116 (line in Coconut source)
    """
    viewStateInitWithConfig :: CommandConfig -> ViewState
    """  #119 (line in Coconut source)
    return ViewState(config)  #120 (line in Coconut source)


#: viewStateInit :: ViewState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewStateInitWithConfig)  #116 (line in Coconut source)


viewStateInit = viewStateInitWithConfig(defaultCommandConfig)  #124 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def updateViewStateWithEvent(event: Event, view: ViewState) -> ViewState:  #127 (line in Coconut source)
    """
    updateViewStateWithEvent :: Event -> ViewState -> ViewState
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(view, updateViewStateWithEventMaybe(event, view))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateViewStateWithEvent)  #127 (line in Coconut source)


if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def updateViewStateWithEventMaybe(event: Event, view: ViewState) -> Maybe[ViewState]:  #134 (line in Coconut source)
        """
    updateViewStateWithEventMaybe :: Event -> ViewState -> Maybe ViewState
    -- Nothing if the event doesn't do anything to it
    """  #134 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #134 (line in Coconut source)
            if _coconut.isinstance(event, _coconut.unhandled_data_type(EventMotion, 1)[0] or EventMotion) or _coconut.isinstance(event, _coconut.unhandled_data_type(EventResize, 1)[0] or EventResize):  #134 (line in Coconut source)
                pass  #134 (line in Coconut source)
            elif _coconut.isinstance(event, _coconut.unhandled_data_type(EventKey, 4)[0] or EventKey):  #134 (line in Coconut source)
                _coconut.match_unhandled(event)  #134 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[1]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Down, 0)[0] or Down) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Up, 0)[0] or Up):  #134 (line in Coconut source)
                    pass  #134 (line in Coconut source)
                else:  #134 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #134 (line in Coconut source)
            else:  #134 (line in Coconut source)
                _coconut.match_must_be_total(event)  #134 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, EventKey, 'EventKey', 4)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Down, 'Down', 0)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, EventKey, 'EventKey', 4)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Up, 'Up', 0)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EventMotion, 'EventMotion', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, EventResize, 'EventResize', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Down, _coconut.typing.cast(Down, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #140 (line in Coconut source)
        if _coconut.isinstance(event, EventKey) and _coconut.bool():  #140 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[1]  #140 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #140 (line in Coconut source)
            key = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[0]  #140 (line in Coconut source)
            modifiers = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[2]  #140 (line in Coconut source)
            _coconut_case_place_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[3]  #140 (line in Coconut source)
            return next(  #141 (line in Coconut source)
                (_done(command, _coconut_case_place_0, view) for command in _meant(view, key, modifiers)),  #142 (line in Coconut source)
                nothing)  #143 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Up, _coconut.typing.cast(Up, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #145 (line in Coconut source)
        if _coconut.isinstance(event, EventKey) and _coconut.bool():  #145 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(EventKey)(event))[1]  #145 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #145 (line in Coconut source)
            return Just(view._replace(  #145 (line in Coconut source)
                viewStateTranslateMark=nothing,  #146 (line in Coconut source)
                viewStateRotateMark=nothing,  #147 (line in Coconut source)
                viewStateScaleMark=nothing))  #148 (line in Coconut source)
        if _coconut.isinstance(event, EventMotion):  #150 (line in Coconut source)
            _coconut_case_place_1 = _coconut.data_fields_tuple(_coconut.fields_of(EventMotion)(event))[0]  #150 (line in Coconut source)
            return (alt)((alt)(view.viewStateScaleMark.__fmap__(_coconut_partial(_scaled, view, _coconut_case_place_1)), (  #151 (line in Coconut source)
                view.viewStateTranslateMark.__fmap__(_coconut_partial(_translated, view, _coconut_case_place_1)))),  #152 (line in Coconut source)
                view.viewStateRotateMark.__fmap__(_coconut_partial(_rotated, view, _coconut_case_place_1)))  #153 (line in Coconut source)
        if _coconut.isinstance(event, EventResize):  #154 (line in Coconut source)
            return nothing  #154 (line in Coconut source)


        raise _coconut.NotImplementedError  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('1 event, view', {"event": 'Event', "view": 'ViewState', "return": 'Maybe[ViewState]'})  #134 (line in Coconut source)
    def updateViewStateWithEventMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """
    updateViewStateWithEventMaybe :: Event -> ViewState -> Maybe ViewState
    -- Nothing if the event doesn't do anything to it
    """  #134 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
        if not TYPE_CHECKING:  #134 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #134 (line in Coconut source)
        if not _coconut_match_check_0:  #140 (line in Coconut source)
            if not TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], EventKey if TYPE_CHECKING or _coconut_type(EventKey) is _coconut_type else _coconut_checkable(EventKey))) if 1 <= _coconut_match_args_len <= 2 else False  #140 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("view" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #140 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("view")  #140 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, EventKey if TYPE_CHECKING or _coconut_type(EventKey) is _coconut_type else _coconut_checkable(EventKey))):  #140 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, EventKey, 'EventKey', 4)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                        _coconut_match_set_name_view = _coconut_match_temp_2  #140 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #140 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_0[0]  #140 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_0[1]  #140 (line in Coconut source)
                            _coconut_match_set_name_modifiers = _coconut_match_temp_0[2]  #140 (line in Coconut source)
                            _coconut_match_set_name_place = _coconut_match_temp_0[3]  #140 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_3, Down if TYPE_CHECKING or _coconut_type(Down) is _coconut_type else _coconut_checkable(Down)):  #140 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Down, 'Down', 0)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                                if _coconut_match_temp_4 is not None:  #140 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                        _coconut_match_check_0 = True  #140 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #140 (line in Coconut source)
                                    _coconut_match_check_0 = None  #140 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_3, Down, 'Down', 0, ())  #140 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #140 (line in Coconut source)
                            _coconut_match_check_0 = None  #140 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, EventKey, 'EventKey', 4, ())  #140 (line in Coconut source)
                if _coconut_match_check_0:  #140 (line in Coconut source)
                    key = _coconut_match_set_name_key  #140 (line in Coconut source)
                    modifiers = _coconut_match_set_name_modifiers  #140 (line in Coconut source)
                    place = _coconut_match_set_name_place  #140 (line in Coconut source)
                    view = _coconut_match_set_name_view  #140 (line in Coconut source)

                    return next(  #141 (line in Coconut source)
                        (_done(command, place, view) for command in _meant(view, key, modifiers)),  #142 (line in Coconut source)
                        nothing)  #143 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("view" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #145 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("view")  #145 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, EventKey if TYPE_CHECKING or _coconut_type(EventKey) is _coconut_type else _coconut_checkable(EventKey))):  #145 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, EventKey, 'EventKey', 4) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_5 else _coconut_match_temp_5  # type: _coconut_matched_fields  #145 (line in Coconut source)
                        _coconut_match_set_name_view = _coconut_match_temp_6  #145 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #145 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[1]  #145 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_8, Up if TYPE_CHECKING or _coconut_type(Up) is _coconut_type else _coconut_checkable(Up)):  #145 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Up, 'Up', 0)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                                if _coconut_match_temp_9 is not None:  #145 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                                        _coconut_match_check_0 = True  #145 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #145 (line in Coconut source)
                                    _coconut_match_check_0 = None  #145 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_8, Up, 'Up', 0, ())  #145 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #145 (line in Coconut source)
                            _coconut_match_check_0 = None  #145 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, EventKey, 'EventKey', 4, ())  #145 (line in Coconut source)
                if _coconut_match_check_0:  #145 (line in Coconut source)
                    view = _coconut_match_set_name_view  #145 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(view._replace(  #145 (line in Coconut source)
                        viewStateTranslateMark=nothing,  #146 (line in Coconut source)
                        viewStateRotateMark=nothing,  #147 (line in Coconut source)
                        viewStateScaleMark=nothing))  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("view" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #150 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("view")  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, EventMotion if TYPE_CHECKING or _coconut_type(EventMotion) is _coconut_type else _coconut_checkable(EventMotion)):  #150 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, EventMotion, 'EventMotion', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                    _coconut_match_set_name_view = _coconut_match_temp_11  #150 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #150 (line in Coconut source)
                        _coconut_match_set_name_place = _coconut_match_temp_12[0]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_0 = True  #150 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #150 (line in Coconut source)
                        _coconut_match_check_0 = None  #150 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, EventMotion, 'EventMotion', 1, ())  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                place = _coconut_match_set_name_place  #150 (line in Coconut source)
                view = _coconut_match_set_name_view  #150 (line in Coconut source)

                return _coconut_tail_call_of((alt))((alt)(view.viewStateScaleMark.__fmap__(_coconut_partial(_scaled, view, place)), (  #151 (line in Coconut source)
                    view.viewStateTranslateMark.__fmap__(_coconut_partial(_translated, view, place)))),  #152 (line in Coconut source)
                    view.viewStateRotateMark.__fmap__(_coconut_partial(_rotated, view, place)))  #153 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 2:  #154 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, EventResize if TYPE_CHECKING or _coconut_type(EventResize) is _coconut_type else _coconut_checkable(EventResize)):  #154 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, EventResize, 'EventResize', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_0 = True  #154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #154 (line in Coconut source)
                        _coconut_match_check_0 = None  #154 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, EventResize, 'EventResize', 1, ())  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)

                return nothing  #154 (line in Coconut source)



        if not _coconut_match_check_0:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def updateViewStateWithEventMaybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #134 (line in Coconut source)




def _meant(view: ViewState, key: Key, modifiers: Modifiers) -> _coconut.typing.Iterable[Command]:  #157 (line in Coconut source)
    """What a key does now: a drag doesn't start while there's one of another kind."""  #158 (line in Coconut source)
    return (  #159 (line in Coconut source)
        command for command, keys in view.viewStateCommands.items()  #160 (line in Coconut source)
        if any((k == key and m in (nothing, Just(modifiers)) for k, m in keys))  #161 (line in Coconut source)
        and not _is_busy(command, view))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_meant)  #157 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    def _is_busy(command: Command, view: ViewState) -> bool:  #166 (line in Coconut source)

        if _coconut.isinstance(command, CTranslate):  #168 (line in Coconut source)
            return nothing != view.viewStateRotateMark or nothing != view.viewStateScaleMark  #169 (line in Coconut source)
        if _coconut.isinstance(command, CRotate):  #170 (line in Coconut source)
            return nothing != view.viewStateTranslateMark or nothing != view.viewStateScaleMark  #171 (line in Coconut source)
        if _coconut.isinstance(command, CScale):  #172 (line in Coconut source)
            return nothing != view.viewStateTranslateMark or nothing != view.viewStateRotateMark  #173 (line in Coconut source)
        return False  #174 (line in Coconut source)


else:  #166 (line in Coconut source)
    @_coconut_match_params('1 command, view', {"command": 'Command', "view": 'ViewState', "return": 'bool'})  #166 (line in Coconut source)
    def _is_busy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #166 (line in Coconut source)
        if not _coconut_match_check_1:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("view" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("view")  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, CTranslate):  #168 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_15, CTranslate, 'CTranslate', 0)  #168 (line in Coconut source)
                    _coconut_match_set_name_view = _coconut_match_temp_16  #168 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                view = _coconut_match_set_name_view  #168 (line in Coconut source)

                return nothing != view.viewStateRotateMark or nothing != view.viewStateScaleMark  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("view" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #170 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("view")  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, CRotate):  #170 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_18, CRotate, 'CRotate', 0)  #170 (line in Coconut source)
                    _coconut_match_set_name_view = _coconut_match_temp_19  #170 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                view = _coconut_match_set_name_view  #170 (line in Coconut source)

                return nothing != view.viewStateTranslateMark or nothing != view.viewStateScaleMark  #171 (line in Coconut source)

        if not _coconut_match_check_1:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("view" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("view")  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, CScale):  #172 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, CScale, 'CScale', 0)  #172 (line in Coconut source)
                    _coconut_match_set_name_view = _coconut_match_temp_22  #172 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_1 = True  #172 (line in Coconut source)
            if _coconut_match_check_1:  #172 (line in Coconut source)
                view = _coconut_match_set_name_view  #172 (line in Coconut source)

                return nothing != view.viewStateTranslateMark or nothing != view.viewStateRotateMark  #173 (line in Coconut source)

        if not _coconut_match_check_1:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 2:  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_1 = True  #174 (line in Coconut source)
            if _coconut_match_check_1:  #174 (line in Coconut source)

                return False  #174 (line in Coconut source)



        if _coconut_match_check_1 is False:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_busy', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)




if TYPE_CHECKING:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def _done(command: Command, place: Point, view: ViewState) -> Maybe[ViewState]:  #177 (line in Coconut source)
        """What a command does when its key goes down."""  #177 (line in Coconut source)

        if _coconut.isinstance(command, CTranslate):  #180 (line in Coconut source)
            return Just(  #180 (line in Coconut source)
                view._replace(viewStateTranslateMark=Just(place)))  #181 (line in Coconut source)
        if _coconut.isinstance(command, CRotate):  #183 (line in Coconut source)
            return Just(view._replace(viewStateRotateMark=Just(place)))  #183 (line in Coconut source)
        if _coconut.isinstance(command, CScale):  #184 (line in Coconut source)
            return Just(view._replace(viewStateScaleMark=Just(place)))  #184 (line in Coconut source)
        return Just(view._replace(  #185 (line in Coconut source)
            viewStateViewPort=_bumped(  #186 (line in Coconut source)
                command, view.viewStateScaleStep, view.viewStateViewPort)))  #187 (line in Coconut source)


else:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    @_coconut_match_params('0 command, place, view', {"command": 'Command', "place": 'Point', "view": 'ViewState', "return": 'Maybe[ViewState]'})  #177 (line in Coconut source)
    def _done(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)
        """What a command does when its key goes down."""  #177 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #177 (line in Coconut source)
        if not _coconut_match_check_2:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("view" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #180 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("place")  #180 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("view")  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, CTranslate):  #180 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_24, CTranslate, 'CTranslate', 0)  #180 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_25  #180 (line in Coconut source)
                    _coconut_match_set_name_view = _coconut_match_temp_26  #180 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_2 = True  #180 (line in Coconut source)
            if _coconut_match_check_2:  #180 (line in Coconut source)
                place = _coconut_match_set_name_place  #180 (line in Coconut source)
                view = _coconut_match_set_name_view  #180 (line in Coconut source)

                return _coconut_tail_call_of(Just)(  #180 (line in Coconut source)
                    view._replace(viewStateTranslateMark=Just(place)))  #181 (line in Coconut source)

        if not _coconut_match_check_2:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("view" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #183 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("place")  #183 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("view")  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, CRotate):  #183 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_28, CRotate, 'CRotate', 0)  #183 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_29  #183 (line in Coconut source)
                    _coconut_match_set_name_view = _coconut_match_temp_30  #183 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_2 = True  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                place = _coconut_match_set_name_place  #183 (line in Coconut source)
                view = _coconut_match_set_name_view  #183 (line in Coconut source)

                return _coconut_tail_call_of(Just)(view._replace(viewStateRotateMark=Just(place)))  #183 (line in Coconut source)

        if not _coconut_match_check_2:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("view" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #184 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("place")  #184 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("view")  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, CScale):  #184 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_32, CScale, 'CScale', 0)  #184 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_33  #184 (line in Coconut source)
                    _coconut_match_set_name_view = _coconut_match_temp_34  #184 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_2 = True  #184 (line in Coconut source)
            if _coconut_match_check_2:  #184 (line in Coconut source)
                place = _coconut_match_set_name_place  #184 (line in Coconut source)
                view = _coconut_match_set_name_view  #184 (line in Coconut source)

                return _coconut_tail_call_of(Just)(view._replace(viewStateScaleMark=Just(place)))  #184 (line in Coconut source)

        if not _coconut_match_check_2:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("command" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("view" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_set_name_command = _coconut_match_args[0]  #185 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("view")  #185 (line in Coconut source)
                _coconut_match_set_name_view = _coconut_match_temp_36  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_2 = True  #185 (line in Coconut source)
            if _coconut_match_check_2:  #185 (line in Coconut source)
                command = _coconut_match_set_name_command  #185 (line in Coconut source)
                view = _coconut_match_set_name_view  #185 (line in Coconut source)

                return _coconut_tail_call_of(Just)(view._replace(  #185 (line in Coconut source)
                    viewStateViewPort=_bumped(  #186 (line in Coconut source)
                        command, view.viewStateScaleStep, view.viewStateViewPort)))  #187 (line in Coconut source)



        if _coconut_match_check_2 is False:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _done', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)




if TYPE_CHECKING:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    def _bumped(command: Command, step: float, port: ViewPort) -> ViewPort:  #192 (line in Coconut source)

        if _coconut.isinstance(command, CBumpZoomOut):  #194 (line in Coconut source)
            return port._replace(viewPortScale=port.viewPortScale * step)  #195 (line in Coconut source)
        if _coconut.isinstance(command, CBumpZoomIn):  #196 (line in Coconut source)
            return port._replace(viewPortScale=port.viewPortScale / step)  #197 (line in Coconut source)
        if _coconut.isinstance(command, CBumpLeft):  #198 (line in Coconut source)
            return _shifted(port, (20, 0))  #198 (line in Coconut source)
        if _coconut.isinstance(command, CBumpRight):  #199 (line in Coconut source)
            return _shifted(port, (-20, 0))  #199 (line in Coconut source)
        if _coconut.isinstance(command, CBumpUp):  #200 (line in Coconut source)
            return _shifted(port, (0, -20))  #200 (line in Coconut source)
        if _coconut.isinstance(command, CBumpDown):  #201 (line in Coconut source)
            return _shifted(port, (0, 20))  #201 (line in Coconut source)
        if _coconut.isinstance(command, CBumpClockwise):  #202 (line in Coconut source)
            return port._replace(  #202 (line in Coconut source)
                viewPortRotate=port.viewPortRotate + 5)  #203 (line in Coconut source)
        if _coconut.isinstance(command, CBumpCClockwise):  #205 (line in Coconut source)
            return port._replace(  #205 (line in Coconut source)
                viewPortRotate=port.viewPortRotate - 5)  #206 (line in Coconut source)
        return viewPortInit  #208 (line in Coconut source)


else:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    @_coconut_match_params('1 command, step, port', {"command": 'Command', "step": 'float', "port": 'ViewPort', "return": 'ViewPort'})  #192 (line in Coconut source)
    def _bumped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #192 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #192 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #192 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #192 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #192 (line in Coconut source)
        if not _coconut_match_check_3:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("step" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("port" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #194 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("step")  #194 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("port")  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, CBumpZoomOut):  #194 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_37, CBumpZoomOut, 'CBumpZoomOut', 0)  #194 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_38  #194 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_39  #194 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_3 = True  #194 (line in Coconut source)
            if _coconut_match_check_3:  #194 (line in Coconut source)
                step = _coconut_match_set_name_step  #194 (line in Coconut source)
                port = _coconut_match_set_name_port  #194 (line in Coconut source)

                return _coconut_tail_call_of(port._replace)(viewPortScale=port.viewPortScale * step)  #195 (line in Coconut source)

        if not _coconut_match_check_3:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("step" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("port" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #196 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("step")  #196 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("port")  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, CBumpZoomIn):  #196 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_match_temp_41, CBumpZoomIn, 'CBumpZoomIn', 0)  #196 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_42  #196 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_43  #196 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_3 = True  #196 (line in Coconut source)
            if _coconut_match_check_3:  #196 (line in Coconut source)
                step = _coconut_match_set_name_step  #196 (line in Coconut source)
                port = _coconut_match_set_name_port  #196 (line in Coconut source)

                return _coconut_tail_call_of(port._replace)(viewPortScale=port.viewPortScale / step)  #197 (line in Coconut source)

        if not _coconut_match_check_3:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("port" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #198 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("port")  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, CBumpLeft):  #198 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_match_temp_45, CBumpLeft, 'CBumpLeft', 0)  #198 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_46  #198 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_3 = True  #198 (line in Coconut source)
            if _coconut_match_check_3:  #198 (line in Coconut source)
                port = _coconut_match_set_name_port  #198 (line in Coconut source)

                return _coconut_tail_call_of(_shifted)(port, (20, 0))  #198 (line in Coconut source)

        if not _coconut_match_check_3:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("port" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("port")  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, CBumpRight):  #199 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_match_temp_48, CBumpRight, 'CBumpRight', 0)  #199 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_49  #199 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_3 = True  #199 (line in Coconut source)
            if _coconut_match_check_3:  #199 (line in Coconut source)
                port = _coconut_match_set_name_port  #199 (line in Coconut source)

                return _coconut_tail_call_of(_shifted)(port, (-20, 0))  #199 (line in Coconut source)

        if not _coconut_match_check_3:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("port" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #200 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("port")  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, CBumpUp):  #200 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_51, CBumpUp, 'CBumpUp', 0)  #200 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_52  #200 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_3 = True  #200 (line in Coconut source)
            if _coconut_match_check_3:  #200 (line in Coconut source)
                port = _coconut_match_set_name_port  #200 (line in Coconut source)

                return _coconut_tail_call_of(_shifted)(port, (0, -20))  #200 (line in Coconut source)

        if not _coconut_match_check_3:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("port" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #201 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("port")  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, CBumpDown):  #201 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_54, CBumpDown, 'CBumpDown', 0)  #201 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_55  #201 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_3 = True  #201 (line in Coconut source)
            if _coconut_match_check_3:  #201 (line in Coconut source)
                port = _coconut_match_set_name_port  #201 (line in Coconut source)

                return _coconut_tail_call_of(_shifted)(port, (0, 20))  #201 (line in Coconut source)

        if not _coconut_match_check_3:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("port" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #202 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("port")  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, CBumpClockwise):  #202 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_57, CBumpClockwise, 'CBumpClockwise', 0)  #202 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_58  #202 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_3 = True  #202 (line in Coconut source)
            if _coconut_match_check_3:  #202 (line in Coconut source)
                port = _coconut_match_set_name_port  #202 (line in Coconut source)

                return _coconut_tail_call_of(port._replace)(  #202 (line in Coconut source)
                    viewPortRotate=port.viewPortRotate + 5)  #203 (line in Coconut source)

        if not _coconut_match_check_3:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("port" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #205 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("port")  #205 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, CBumpCClockwise):  #205 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_data_fields(_coconut_match_temp_60, CBumpCClockwise, 'CBumpCClockwise', 0)  #205 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_61  #205 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_3 = True  #205 (line in Coconut source)
            if _coconut_match_check_3:  #205 (line in Coconut source)
                port = _coconut_match_set_name_port  #205 (line in Coconut source)

                return _coconut_tail_call_of(port._replace)(  #205 (line in Coconut source)
                    viewPortRotate=port.viewPortRotate - 5)  #206 (line in Coconut source)

        if not _coconut_match_check_3:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 3:  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_3 = True  #208 (line in Coconut source)
            if _coconut_match_check_3:  #208 (line in Coconut source)

                return viewPortInit  #208 (line in Coconut source)



        if _coconut_match_check_3 is False:  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bumped', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)




@_coconut_tco  #211 (line in Coconut source)
def _shifted(port: ViewPort, by: Vector) -> ViewPort:  #211 (line in Coconut source)
    """A view that's moved by so many pixels of the window, whichever way it's turned."""  #212 (line in Coconut source)
    return _coconut_tail_call_of(port._replace)(viewPortTranslate=subV(  #213 (line in Coconut source)
        port.viewPortTranslate,  #214 (line in Coconut source)
        rotateV(degToRad(port.viewPortRotate), mulSV(1 / port.viewPortScale, by))))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shifted)  #211 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def _translated(view: ViewState, place: Point, mark: Point) -> ViewState:  #219 (line in Coconut source)
    return _coconut_tail_call_of(view._replace)(  #219 (line in Coconut source)
        viewStateViewPort=_shifted(view.viewStateViewPort, subV(mark, place)),  #220 (line in Coconut source)
        viewStateTranslateMark=Just(place))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_translated)  #219 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _rotated(view: ViewState, place: Point, mark: Point) -> ViewState:  #225 (line in Coconut source)
    _coconut_where_port_0 = view.viewStateViewPort  #233 (line in Coconut source)


    return _coconut_tail_call_of(view._replace)(  #225 (line in Coconut source)
        viewStateViewPort=_coconut_where_port_0._replace(  #226 (line in Coconut source)
            viewPortRotate=(  #227 (line in Coconut source)
                _coconut_where_port_0.viewPortRotate - view.viewStateRotateFactor * (place[0] - mark[0]))),  #228 (line in Coconut source)
        viewStateRotateMark=Just(place))  #231 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rotated)  #225 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _scaled(view: ViewState, place: Point, mark: Point) -> ViewState:  #236 (line in Coconut source)
    _coconut_where_port_1 = view.viewStateViewPort  #246 (line in Coconut source)


    return _coconut_tail_call_of(view._replace)(  #236 (line in Coconut source)
        viewStateViewPort=_coconut_where_port_1._replace(  #237 (line in Coconut source)
            # (not so small that there's nothing to see, or upside down)
            viewPortScale=max(  #239 (line in Coconut source)
                0.01,  #240 (line in Coconut source)
                _coconut_where_port_1.viewPortScale * (1 + view.viewStateScaleFactor * (mark[1] - place[1])))),  #241 (line in Coconut source)
        viewStateScaleMark=Just(place))  #244 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scaled)  #236 (line in Coconut source)


__all__ = [  #249 (line in Coconut source)
    "Command",  #250 (line in Coconut source)
    "CRestore",  #251 (line in Coconut source)
    "CTranslate",  #252 (line in Coconut source)
    "CRotate",  #253 (line in Coconut source)
    "CScale",  #254 (line in Coconut source)
    "CBumpZoomOut",  #255 (line in Coconut source)
    "CBumpZoomIn",  #256 (line in Coconut source)
    "CBumpLeft",  #257 (line in Coconut source)
    "CBumpRight",  #258 (line in Coconut source)
    "CBumpUp",  #259 (line in Coconut source)
    "CBumpDown",  #260 (line in Coconut source)
    "CBumpClockwise",  #261 (line in Coconut source)
    "CBumpCClockwise",  #262 (line in Coconut source)
    "CommandConfig",  #263 (line in Coconut source)
    "defaultCommandConfig",  #264 (line in Coconut source)
    "ViewState",  #265 (line in Coconut source)
    "viewStateInit",  #266 (line in Coconut source)
    "viewStateInitWithConfig",  #267 (line in Coconut source)
    "updateViewStateWithEvent",  #268 (line in Coconut source)
    "updateViewStateWithEventMaybe"]  #269 (line in Coconut source)
