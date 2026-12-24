#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xba2fddc5

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Brick/AttrMap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.AttrMap: which colors and styles go with which names.

    attrMap(white `on` blue, [
        (attrName("error"), fg(red)),
        (attrName("error") <> attrName("fatal"), style(bold)),
    ])

Names have parts, and one gets what it doesn't say from the names that it
starts with, and then from the default: a fatal error is bold red on blue.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.Graphics.Vty.Attributes import Attr  #15 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import MaybeDefault  #15 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import SetTo  #15 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Style  #15 (line in Coconut source)
from prelude.base.deriving import deriving  #16 (line in Coconut source)
from prelude.base.deriving import Ord  #16 (line in Coconut source)
from prelude.base.deriving import Read  #16 (line in Coconut source)


if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_AttrName(_coconut.data_ops, _coconut.typing.NamedTuple("AttrName", [("components", 'T.Tuple[str, ...]')])):  #20 (line in Coconut source)
        pass  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_data_fields_AttrName = _coconut.typing.NamedTuple("AttrName", [("components", 'T.Tuple[str, ...]')])  #20 (line in Coconut source)
@deriving(Ord, Read)  #19 (line in Coconut source)
class AttrName(_coconut_data_fields_AttrName):  #20 (line in Coconut source)
    """data AttrName -- instance Monoid, Ord, Read, Show AttrName"""  #21 (line in Coconut source)

    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('components',)  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        components: T.Tuple[str, ...]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (components,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

    @staticmethod  #23 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    def __mempty__() -> AttrName:  #24 (line in Coconut source)
        return _coconut_tail_call_of(AttrName)(())  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __mappend__(self, other: AttrName) -> AttrName:  #26 (line in Coconut source)
        return _coconut_tail_call_of(AttrName)(self.components + other.components)  #26 (line in Coconut source)


    @_coconut_tco  #28 (line in Coconut source)
    def __add__(self, other: AttrName) -> AttrName:  #28 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #28 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('components',))  #28 (line in Coconut source)

class _coconut_union_AttrMap(_coconut.union_base):  #31 (line in Coconut source)
    """
    data AttrMap -- a default, and an Attr for some names; or the same one for every name
    """  #34 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_AttrMap], _coconut.typing.Type[_ForceAttr], _coconut.typing.Type[_ForceAttrAllowStyle]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AttrMap]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('_AttrMap', '_ForceAttr', '_ForceAttrAllowStyle')  #31 (line in Coconut source)
_coconut.class_named(_coconut_py_str('AttrMap'))(_coconut_union_AttrMap)  #31 (line in Coconut source)
class _AttrMap(_coconut_union_AttrMap, _coconut.typing.NamedTuple("_AttrMap", [("default", 'Attr'), ("attrs", 'T.Any')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('default', 'attrs')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        default: Attr  #35 (line in Coconut source)
        attrs: T.Any  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default, attrs,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('default', 'attrs'))  #35 (line in Coconut source)
class _ForceAttr(_coconut_union_AttrMap, _coconut.typing.NamedTuple("_ForceAttr", [("forced", 'Attr')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('forced',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        forced: Attr  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (forced,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('forced',))  #36 (line in Coconut source)
class _ForceAttrAllowStyle(_coconut_union_AttrMap, _coconut.typing.NamedTuple("_ForceAttrAllowStyle", [("forced", 'Attr'), ("inner", 'AttrMap')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('forced', 'inner')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        forced: Attr  #37 (line in Coconut source)
        inner: AttrMap  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (forced, inner,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('forced', 'inner'))  #37 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    AttrMap = _AttrMap | _ForceAttr | _ForceAttrAllowStyle  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_AttrMap.__union_variants__ = (_AttrMap, _ForceAttr, _ForceAttrAllowStyle)  #31 (line in Coconut source)
    _coconut_union_AttrMap.__union__ = _coconut_union_AttrMap  #31 (line in Coconut source)
    AttrMap = _coconut_union_AttrMap  #31 (line in Coconut source)

@_coconut_tco  #40 (line in Coconut source)
def attrName(name: str) -> AttrName:  #40 (line in Coconut source)
    """attrName :: String -> AttrName -- with one part; join them with <>"""  #41 (line in Coconut source)
    return _coconut_tail_call_of(AttrName)((name,))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrName)  #40 (line in Coconut source)


def attrNameComponents(name: AttrName) -> T.List[str]:  #45 (line in Coconut source)
    """attrNameComponents :: AttrName -> [String]"""  #46 (line in Coconut source)
    return list(name.components)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrNameComponents)  #45 (line in Coconut source)


def attrMap(default: Attr, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, Attr])]) -> AttrMap:  #50 (line in Coconut source)
    """attrMap :: Attr -> [(AttrName, Attr)] -> AttrMap"""  #51 (line in Coconut source)
    return _AttrMap(default, frozendict(pairs))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrMap)  #50 (line in Coconut source)


def forceAttrMap(attr: Attr) -> AttrMap:  #55 (line in Coconut source)
    """forceAttrMap :: Attr -> AttrMap -- every name is this"""  #56 (line in Coconut source)
    return _ForceAttr(attr)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceAttrMap)  #55 (line in Coconut source)


def forceAttrMapAllowStyle(attr: Attr, attrs: AttrMap) -> AttrMap:  #60 (line in Coconut source)
    """forceAttrMapAllowStyle :: Attr -> AttrMap -> AttrMap -- except for their styles"""  #61 (line in Coconut source)
    return _ForceAttrAllowStyle(attr, attrs)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceAttrMapAllowStyle)  #60 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _combine_styles(x: MaybeDefault[Style], y: MaybeDefault[Style]) -> MaybeDefault[Style]:  #65 (line in Coconut source)
    _coconut_case_match_to_0 = (x, y)  #66 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #67 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_sentinel  #67 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_sentinel  #67 (line in Coconut source)
        a = _coconut_sentinel  #67 (line in Coconut source)
        b = _coconut_sentinel  #67 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #67 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #67 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #67 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_0, SetTo)) and (_coconut.isinstance(_coconut_match_temp_1, SetTo)):  #67 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
            if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #67 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_2[0]  #67 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_3[0]  #67 (line in Coconut source)
                _coconut_case_match_check_0 = True  #67 (line in Coconut source)
    if _coconut_case_match_check_0:  #67 (line in Coconut source)
        a = _coconut_match_set_name_a  #67 (line in Coconut source)
        b = _coconut_match_set_name_b  #67 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #67 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (SetTo(a), SetTo(b)) = SetTo(a | b)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #67 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #67 (line in Coconut source)
        return _coconut_tail_call_of(SetTo)(a | b)  #67 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #68 (line in Coconut source)
        if not TYPE_CHECKING:  #68 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #68 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #68 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #68 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0[1]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, SetTo):  #68 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #68 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #68 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, SetTo(_)) = y\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #68 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #68 (line in Coconut source)
            return y  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #69 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SetTo):  #69 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #69 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #69 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (SetTo(_), _) = x\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
            return x  #69 (line in Coconut source)
    return y  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine_styles)  #65 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #73 (line in Coconut source)

def _second_set(x: MaybeDefault[_coconut_typevar_A_0], y: MaybeDefault[_coconut_typevar_A_0]) -> MaybeDefault[_coconut_typevar_A_0]:  #73 (line in Coconut source)
    return y if (isinstance)(y, SetTo) or not (isinstance)(x, SetTo) else x  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_second_set)  #73 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _combine(x: Attr, y: Attr) -> Attr:  #77 (line in Coconut source)
    """The second, with what it doesn't say from the first."""  #78 (line in Coconut source)
    return _coconut_tail_call_of(Attr)(  #79 (line in Coconut source)
        _combine_styles(x.attrStyle, y.attrStyle),  #80 (line in Coconut source)
        _second_set(x.attrForeColor, y.attrForeColor),  #81 (line in Coconut source)
        _second_set(x.attrBackColor, y.attrBackColor),  #82 (line in Coconut source)
        _second_set(x.attrURL, y.attrURL))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #77 (line in Coconut source)


if TYPE_CHECKING:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def mergeWithDefault(attr: Attr, attrs: AttrMap) -> Attr:  #87 (line in Coconut source)
        """mergeWithDefault :: Attr -> AttrMap -> Attr -- what it doesn't say is from the map's default"""  #87 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #87 (line in Coconut source)
            if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle) or _coconut.isinstance(attrs, _AttrMap):  #87 (line in Coconut source)
                pass  #87 (line in Coconut source)
            else:  #87 (line in Coconut source)
                _coconut.match_must_be_total(attrs)  #87 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr):  #90 (line in Coconut source)
            _coconut_case_forced_0 = attrs.forced  #90 (line in Coconut source)
            return _coconut_case_forced_0  #90 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #91 (line in Coconut source)
            _coconut_case_forced_1 = attrs.forced  #91 (line in Coconut source)
            return _coconut_case_forced_1  #91 (line in Coconut source)
        if _coconut.isinstance(attrs, _AttrMap):  #92 (line in Coconut source)
            default = attrs.default  #92 (line in Coconut source)
            return _combine(default, attr)  #92 (line in Coconut source)


        raise _coconut.NotImplementedError  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('2 attr, attrs', {"attr": 'Attr', "attrs": 'AttrMap', "return": 'Attr'})  #88 (line in Coconut source)
    def mergeWithDefault(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """mergeWithDefault :: Attr -> AttrMap -> Attr -- what it doesn't say is from the map's default"""  #87 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _ForceAttr):  #90 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _ForceAttr and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, _ForceAttr, '_ForceAttr', 1)  #90 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_9[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #90 (line in Coconut source)

                return forced  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _ForceAttrAllowStyle):  #91 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #91 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_11[0]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #91 (line in Coconut source)

                return forced  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attr" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _AttrMap):  #92 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _AttrMap and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, _AttrMap, '_AttrMap', 2)  #92 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_13[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #92 (line in Coconut source)
                default = _coconut_match_set_name_default  #92 (line in Coconut source)

                return _coconut_tail_call_of(_combine)(default, attr)  #92 (line in Coconut source)



        if _coconut_match_check_0 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mergeWithDefault:', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




if TYPE_CHECKING:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def attrMapLookup(name: AttrName, attrs: AttrMap) -> Attr:  #95 (line in Coconut source)
        """attrMapLookup :: AttrName -> AttrMap -> Attr"""  #95 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #95 (line in Coconut source)
            if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #95 (line in Coconut source)
                pass  #95 (line in Coconut source)
            elif _coconut.isinstance(attrs, _AttrMap):  #95 (line in Coconut source)
                _coconut.match_unhandled(attrs)  #95 (line in Coconut source)
                if _coconut.isinstance(name, AttrName):  #95 (line in Coconut source)
                    pass  #95 (line in Coconut source)
                else:  #95 (line in Coconut source)
                    _coconut.match_must_be_total(name)  #95 (line in Coconut source)
            else:  #95 (line in Coconut source)
                _coconut.match_must_be_total(attrs)  #95 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr):  #98 (line in Coconut source)
            _coconut_case_forced_2 = attrs.forced  #98 (line in Coconut source)
            return _coconut_case_forced_2  #98 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #99 (line in Coconut source)
            _coconut_case_forced_3 = attrs.forced  #99 (line in Coconut source)
            inner = attrs.inner  #99 (line in Coconut source)
            return _coconut_case_forced_3._replace(  #99 (line in Coconut source)
                attrStyle=_combine_styles(_coconut_case_forced_3.attrStyle, attrMapLookup(name, inner).attrStyle))  #100 (line in Coconut source)
        if _coconut.isinstance(name, AttrName) and _coconut.isinstance(attrs, _AttrMap):  #102 (line in Coconut source)
            parts = name.components  #102 (line in Coconut source)
            default = attrs.default  #102 (line in Coconut source)
            _coconut_case_attrs_0 = attrs.attrs  #102 (line in Coconut source)
            return reduce(  #102 (line in Coconut source)
                _combine,  #103 (line in Coconut source)
                [_coconut_case_attrs_0[n] for size in range(1, len(parts) + 1) for n in [AttrName(parts[:size]),] if n in _coconut_case_attrs_0], default)  #104 (line in Coconut source)


        raise _coconut.NotImplementedError  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    @_coconut_match_params('2 name, attrs', {"name": 'AttrName', "attrs": 'AttrMap', "return": 'Attr'})  #96 (line in Coconut source)
    def attrMapLookup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)
        """attrMapLookup :: AttrName -> AttrMap -> Attr"""  #95 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        if not _coconut_match_check_1:  #98 (line in Coconut source)
            if _coconut_match_args_len == 2:  #98 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _ForceAttr):  #98 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _ForceAttr and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, _ForceAttr, '_ForceAttr', 1)  #98 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_15[0]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #98 (line in Coconut source)

                return forced  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #99 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #99 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _ForceAttrAllowStyle):  #99 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #99 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_17[0]  #99 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_17[1]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                name = _coconut_match_set_name_name  #99 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #99 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #99 (line in Coconut source)

                return _coconut_tail_call_of(forced._replace)(  #99 (line in Coconut source)
                    attrStyle=_combine_styles(forced.attrStyle, attrMapLookup(name, inner).attrStyle))  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #102 (line in Coconut source)
            if _coconut_match_args_len == 2:  #102 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #102 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #102 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, AttrName)) and (_coconut.isinstance(_coconut_match_temp_19, _AttrMap)):  #102 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_18, AttrName, 'AttrName', 1)  #102 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _AttrMap and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, _AttrMap, '_AttrMap', 2)  #102 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #102 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_20[0]  #102 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_21[0]  #102 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_21[1]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #102 (line in Coconut source)
                default = _coconut_match_set_name_default  #102 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #102 (line in Coconut source)

                return reduce(  #102 (line in Coconut source)
                    _combine,  #103 (line in Coconut source)
                    [attrs[n] for size in range(1, len(parts) + 1) for n in [AttrName(parts[:size]),] if n in attrs],  #104 (line in Coconut source)
                    default)  #105 (line in Coconut source)



        if _coconut_match_check_1 is False:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def attrMapLookup:', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)




if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def getDefaultAttr(attrs: AttrMap) -> Attr:  #109 (line in Coconut source)
        """getDefaultAttr :: AttrMap -> Attr"""  #109 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #109 (line in Coconut source)
            if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle) or _coconut.isinstance(attrs, _AttrMap):  #109 (line in Coconut source)
                pass  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                _coconut.match_must_be_total(attrs)  #109 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr):  #112 (line in Coconut source)
            forced = attrs.forced  #112 (line in Coconut source)
            return forced  #112 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #113 (line in Coconut source)
            inner = attrs.inner  #113 (line in Coconut source)
            return getDefaultAttr(inner)  #113 (line in Coconut source)
        if _coconut.isinstance(attrs, _AttrMap):  #114 (line in Coconut source)
            default = attrs.default  #114 (line in Coconut source)
            return default  #114 (line in Coconut source)


        raise _coconut.NotImplementedError  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('1 attrs', {"attrs": 'AttrMap', "return": 'Attr'})  #110 (line in Coconut source)
    def getDefaultAttr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """getDefaultAttr :: AttrMap -> Attr"""  #109 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #109 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #109 (line in Coconut source)
        while True:  #109 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #109 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
            if not _coconut_match_check_2:  #112 (line in Coconut source)
                if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #112 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, _ForceAttr):  #112 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _ForceAttr and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, _ForceAttr, '_ForceAttr', 1)  #112 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #112 (line in Coconut source)
                            _coconut_match_set_name_forced = _coconut_match_temp_23[0]  #112 (line in Coconut source)
                            if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                _coconut_match_check_2 = True  #112 (line in Coconut source)
                if _coconut_match_check_2:  #112 (line in Coconut source)
                    forced = _coconut_match_set_name_forced  #112 (line in Coconut source)

                    return forced  #112 (line in Coconut source)

            if not _coconut_match_check_2:  #113 (line in Coconut source)
                if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, _ForceAttrAllowStyle):  #113 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #113 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #113 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_25[1]  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_2 = True  #113 (line in Coconut source)
                if _coconut_match_check_2:  #113 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #113 (line in Coconut source)

                    try:  #113 (line in Coconut source)
                        _coconut_tre_check_0 = getDefaultAttr is _coconut_recursive_func_0  #113 (line in Coconut source)
                    except _coconut.NameError:  #113 (line in Coconut source)
                        _coconut_tre_check_0 = False  #113 (line in Coconut source)
                    if _coconut_tre_check_0:  #113 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(inner)  #113 (line in Coconut source)
                        continue  #113 (line in Coconut source)
                    else:  #113 (line in Coconut source)
                        return _coconut_tail_call_of(getDefaultAttr)(inner)  #113 (line in Coconut source)


            if not _coconut_match_check_2:  #114 (line in Coconut source)
                if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #114 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, _AttrMap):  #114 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _AttrMap and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, _AttrMap, '_AttrMap', 2)  #114 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #114 (line in Coconut source)
                            _coconut_match_set_name_default = _coconut_match_temp_27[0]  #114 (line in Coconut source)
                            if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                _coconut_match_check_2 = True  #114 (line in Coconut source)
                if _coconut_match_check_2:  #114 (line in Coconut source)
                    default = _coconut_match_set_name_default  #114 (line in Coconut source)

                    return default  #114 (line in Coconut source)



            if _coconut_match_check_2 is False:  #109 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def getDefaultAttr:', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
            return None  #109 (line in Coconut source)

    _coconut_recursive_func_0 = getDefaultAttr  #109 (line in Coconut source)



if TYPE_CHECKING:  #117 (line in Coconut source)
    def setDefaultAttr(attr: Attr, attrs: AttrMap) -> AttrMap:  #117 (line in Coconut source)
        """setDefaultAttr :: Attr -> AttrMap -> AttrMap"""  #117 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #117 (line in Coconut source)
            if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle) or _coconut.isinstance(attrs, _AttrMap):  #117 (line in Coconut source)
                pass  #117 (line in Coconut source)
            else:  #117 (line in Coconut source)
                _coconut.match_must_be_total(attrs)  #117 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr):  #120 (line in Coconut source)
            _coconut_case_forced_4 = attrs.forced  #120 (line in Coconut source)
            return _ForceAttr(_coconut_case_forced_4)  #120 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #121 (line in Coconut source)
            _coconut_case_forced_5 = attrs.forced  #121 (line in Coconut source)
            inner = attrs.inner  #121 (line in Coconut source)
            return _ForceAttrAllowStyle(_coconut_case_forced_5, setDefaultAttr(attr, inner))  #121 (line in Coconut source)
        if _coconut.isinstance(attrs, _AttrMap):  #122 (line in Coconut source)
            _coconut_case_attrs_1 = attrs.attrs  #122 (line in Coconut source)
            return _AttrMap(attr, _coconut_case_attrs_1)  #122 (line in Coconut source)


        raise _coconut.NotImplementedError  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    @_coconut_match_params('2 attr, attrs', {"attr": 'Attr', "attrs": 'AttrMap', "return": 'AttrMap'})  #117 (line in Coconut source)
    def setDefaultAttr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """setDefaultAttr :: Attr -> AttrMap -> AttrMap"""  #117 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        if not _coconut_match_check_3:  #120 (line in Coconut source)
            if _coconut_match_args_len == 2:  #120 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _ForceAttr):  #120 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _ForceAttr and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, _ForceAttr, '_ForceAttr', 1)  #120 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_29[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_3 = True  #120 (line in Coconut source)
            if _coconut_match_check_3:  #120 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #120 (line in Coconut source)

                return _ForceAttr(forced)  #120 (line in Coconut source)

        if not _coconut_match_check_3:  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attr" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, _ForceAttrAllowStyle):  #121 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #121 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_31[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_31[1]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_3 = True  #121 (line in Coconut source)
            if _coconut_match_check_3:  #121 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #121 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #121 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #121 (line in Coconut source)

                return _ForceAttrAllowStyle(forced, setDefaultAttr(attr, inner))  #121 (line in Coconut source)

        if not _coconut_match_check_3:  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attr" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _AttrMap):  #122 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _AttrMap and _coconut.len(_coconut_match_temp_32) == 2 else _coconut_match_data_fields(_coconut_match_temp_32, _AttrMap, '_AttrMap', 2)  #122 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_33[1]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_3 = True  #122 (line in Coconut source)
            if _coconut_match_check_3:  #122 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #122 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #122 (line in Coconut source)

                return _AttrMap(attr, attrs)  #122 (line in Coconut source)



        if _coconut_match_check_3 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def setDefaultAttr:', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)




if TYPE_CHECKING:  #125 (line in Coconut source)
    def applyAttrMappings(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, Attr])], attrs: AttrMap) -> AttrMap:  #125 (line in Coconut source)
        """applyAttrMappings :: [(AttrName, Attr)] -> AttrMap -> AttrMap -- over those that it has"""  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle) or _coconut.isinstance(attrs, _AttrMap):  #125 (line in Coconut source)
                pass  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(attrs)  #125 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr):  #128 (line in Coconut source)
            _coconut_case_forced_6 = attrs.forced  #128 (line in Coconut source)
            return _ForceAttr(_coconut_case_forced_6)  #128 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #129 (line in Coconut source)
            _coconut_case_forced_7 = attrs.forced  #129 (line in Coconut source)
            inner = attrs.inner  #129 (line in Coconut source)
            return _ForceAttrAllowStyle(_coconut_case_forced_7, applyAttrMappings(pairs, inner))  #129 (line in Coconut source)
        if _coconut.isinstance(attrs, _AttrMap):  #130 (line in Coconut source)
            default = attrs.default  #130 (line in Coconut source)
            _coconut_case_attrs_2 = attrs.attrs  #130 (line in Coconut source)
            return _AttrMap(default, _coconut_case_attrs_2 | dict(pairs))  #130 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_match_params('2 pairs, attrs', {"pairs": '_coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, Attr])]', "attrs": 'AttrMap', "return": 'AttrMap'})  #125 (line in Coconut source)
    def applyAttrMappings(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """applyAttrMappings :: [(AttrName, Attr)] -> AttrMap -> AttrMap -- over those that it has"""  #125 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_4:  #128 (line in Coconut source)
            if _coconut_match_args_len == 2:  #128 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, _ForceAttr):  #128 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is _ForceAttr and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, _ForceAttr, '_ForceAttr', 1)  #128 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_35[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_4 = True  #128 (line in Coconut source)
            if _coconut_match_check_4:  #128 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #128 (line in Coconut source)

                return _ForceAttr(forced)  #128 (line in Coconut source)

        if not _coconut_match_check_4:  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pairs" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, _ForceAttrAllowStyle):  #129 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #129 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_37[0]  #129 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_37[1]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_4 = True  #129 (line in Coconut source)
            if _coconut_match_check_4:  #129 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #129 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #129 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #129 (line in Coconut source)

                return _ForceAttrAllowStyle(forced, applyAttrMappings(pairs, inner))  #129 (line in Coconut source)

        if not _coconut_match_check_4:  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pairs" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _AttrMap):  #130 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is _AttrMap and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, _AttrMap, '_AttrMap', 2)  #130 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_39[0]  #130 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_39[1]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_4 = True  #130 (line in Coconut source)
            if _coconut_match_check_4:  #130 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #130 (line in Coconut source)
                default = _coconut_match_set_name_default  #130 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #130 (line in Coconut source)

                return _AttrMap(default, attrs | dict(pairs))  #130 (line in Coconut source)



        if _coconut_match_check_4 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyAttrMappings:', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




@_coconut_tco  #133 (line in Coconut source)
def mapAttrName(from_: AttrName, onto: AttrName, attrs: AttrMap) -> AttrMap:  #133 (line in Coconut source)
    """mapAttrName :: AttrName -> AttrName -> AttrMap -> AttrMap -- the second is what the first is"""  #134 (line in Coconut source)
    return _coconut_tail_call_of(applyAttrMappings)([(onto, attrMapLookup(from_, attrs)),], attrs)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAttrName)  #133 (line in Coconut source)


def mapAttrNames(names: _coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, AttrName])], attrs: AttrMap) -> AttrMap:  #138 (line in Coconut source)
    """mapAttrNames :: [(AttrName, AttrName)] -> AttrMap -> AttrMap"""  #139 (line in Coconut source)
    return reduce(lambda so_far, pair: mapAttrName(*pair, so_far), reversed(list(names)), attrs)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAttrNames)  #138 (line in Coconut source)


__all__ = [  #143 (line in Coconut source)
    "AttrName",  #144 (line in Coconut source)
    "AttrMap",  #145 (line in Coconut source)
    "attrName",  #146 (line in Coconut source)
    "attrNameComponents",  #147 (line in Coconut source)
    "attrMap",  #148 (line in Coconut source)
    "forceAttrMap",  #149 (line in Coconut source)
    "forceAttrMapAllowStyle",  #150 (line in Coconut source)
    "mergeWithDefault",  #151 (line in Coconut source)
    "attrMapLookup",  #152 (line in Coconut source)
    "getDefaultAttr",  #153 (line in Coconut source)
    "setDefaultAttr",  #154 (line in Coconut source)
    "applyAttrMappings",  #155 (line in Coconut source)
    "mapAttrName",  #156 (line in Coconut source)
    "mapAttrNames"]  #157 (line in Coconut source)
