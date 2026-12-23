#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa3865b6f

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
from prelude.util import deriving  #16 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_AttrName(_coconut.data_ops, _coconut.typing.NamedTuple("AttrName", [("components", 'T.Tuple[str, ...]')])):  #19 (line in Coconut source)
        pass  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_data_fields_AttrName = _coconut.typing.NamedTuple("AttrName", [("components", 'T.Tuple[str, ...]')])  #19 (line in Coconut source)
class AttrName(_coconut_data_fields_AttrName):  #19 (line in Coconut source)
    """data AttrName -- instance Monoid, Ord, Read, Show AttrName"""  #20 (line in Coconut source)

    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('components',)  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        components: T.Tuple[str, ...]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (components,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

    @staticmethod  #22 (line in Coconut source)
    def __mempty__() -> AttrName:  #23 (line in Coconut source)
        return AttrName(())  #23 (line in Coconut source)


    def __mappend__(self, other: AttrName) -> AttrName:  #25 (line in Coconut source)
        return AttrName(self.components + other.components)  #25 (line in Coconut source)


    @_coconut_tco  #27 (line in Coconut source)
    def __add__(self, other: AttrName) -> AttrName:  #27 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #27 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('components',))  #27 (line in Coconut source)

deriving("Ord", "Read")(AttrName)  #30 (line in Coconut source)


class _coconut_union_AttrMap(_coconut.union_base):  #33 (line in Coconut source)
    """
    data AttrMap -- a default, and an Attr for some names; or the same one for every name
    """  #36 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_AttrMap], _coconut.typing.Type[_ForceAttr], _coconut.typing.Type[_ForceAttrAllowStyle]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AttrMap]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('_AttrMap', '_ForceAttr', '_ForceAttrAllowStyle')  #33 (line in Coconut source)
_coconut.class_named(_coconut_py_str('AttrMap'))(_coconut_union_AttrMap)  #33 (line in Coconut source)
class _AttrMap(_coconut_union_AttrMap, _coconut.typing.NamedTuple("_AttrMap", [("default", 'Attr'), ("attrs", 'T.Any')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('default', 'attrs')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        default: Attr  #37 (line in Coconut source)
        attrs: T.Any  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default, attrs,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('default', 'attrs'))  #37 (line in Coconut source)
class _ForceAttr(_coconut_union_AttrMap, _coconut.typing.NamedTuple("_ForceAttr", [("forced", 'Attr')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('forced',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        forced: Attr  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (forced,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('forced',))  #38 (line in Coconut source)
class _ForceAttrAllowStyle(_coconut_union_AttrMap, _coconut.typing.NamedTuple("_ForceAttrAllowStyle", [("forced", 'Attr'), ("inner", 'AttrMap')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('forced', 'inner')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        forced: Attr  #39 (line in Coconut source)
        inner: AttrMap  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (forced, inner,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('forced', 'inner'))  #39 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    AttrMap = _AttrMap | _ForceAttr | _ForceAttrAllowStyle  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_AttrMap.__union_variants__ = (_AttrMap, _ForceAttr, _ForceAttrAllowStyle)  #33 (line in Coconut source)
    _coconut_union_AttrMap.__union__ = _coconut_union_AttrMap  #33 (line in Coconut source)
    AttrMap = _coconut_union_AttrMap  #33 (line in Coconut source)

def attrName(name: str) -> AttrName:  #42 (line in Coconut source)
    """attrName :: String -> AttrName -- with one part; join them with <>"""  #43 (line in Coconut source)
    return AttrName((name,))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrName)  #42 (line in Coconut source)


def attrNameComponents(name: AttrName) -> T.List[str]:  #47 (line in Coconut source)
    """attrNameComponents :: AttrName -> [String]"""  #48 (line in Coconut source)
    return list(name.components)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrNameComponents)  #47 (line in Coconut source)


def attrMap(default: Attr, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, Attr])]) -> AttrMap:  #52 (line in Coconut source)
    """attrMap :: Attr -> [(AttrName, Attr)] -> AttrMap"""  #53 (line in Coconut source)
    return _AttrMap(default, frozendict(pairs))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrMap)  #52 (line in Coconut source)


def forceAttrMap(attr: Attr) -> AttrMap:  #57 (line in Coconut source)
    """forceAttrMap :: Attr -> AttrMap -- every name is this"""  #58 (line in Coconut source)
    return _ForceAttr(attr)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceAttrMap)  #57 (line in Coconut source)


def forceAttrMapAllowStyle(attr: Attr, attrs: AttrMap) -> AttrMap:  #62 (line in Coconut source)
    """forceAttrMapAllowStyle :: Attr -> AttrMap -> AttrMap -- except for their styles"""  #63 (line in Coconut source)
    return _ForceAttrAllowStyle(attr, attrs)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceAttrMapAllowStyle)  #62 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _combine_styles(x: MaybeDefault[Style], y: MaybeDefault[Style]) -> MaybeDefault[Style]:  #67 (line in Coconut source)
    _coconut_case_match_to_0 = (x, y)  #68 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #69 (line in Coconut source)
    if TYPE_CHECKING:  #69 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #69 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_sentinel  #69 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_sentinel  #69 (line in Coconut source)
        a = _coconut_sentinel  #69 (line in Coconut source)
        b = _coconut_sentinel  #69 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #69 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #69 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #69 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_0, SetTo)) and (_coconut.isinstance(_coconut_match_temp_1, SetTo)):  #69 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
            if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #69 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_2[0]  #69 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_3[0]  #69 (line in Coconut source)
                _coconut_case_match_check_0 = True  #69 (line in Coconut source)
    if _coconut_case_match_check_0:  #69 (line in Coconut source)
        a = _coconut_match_set_name_a  #69 (line in Coconut source)
        b = _coconut_match_set_name_b  #69 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #69 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (SetTo(a), SetTo(b)) = SetTo(a | b)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
        return _coconut_tail_call_of(SetTo)(a | b)  #69 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #70 (line in Coconut source)
        if not TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #70 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #70 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #70 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0[1]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, SetTo):  #70 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #70 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #70 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, SetTo(_)) = y\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #70 (line in Coconut source)
            return y  #70 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #71 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #71 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #71 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SetTo):  #71 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #71 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #71 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (SetTo(_), _) = x\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #71 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #71 (line in Coconut source)
            return x  #71 (line in Coconut source)
    return y  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine_styles)  #67 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #75 (line in Coconut source)

def _second_set(x: MaybeDefault[_coconut_typevar_A_0], y: MaybeDefault[_coconut_typevar_A_0]) -> MaybeDefault[_coconut_typevar_A_0]:  #75 (line in Coconut source)
    return y if (isinstance)(y, SetTo) or not (isinstance)(x, SetTo) else x  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_second_set)  #75 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _combine(x: Attr, y: Attr) -> Attr:  #79 (line in Coconut source)
    """The second, with what it doesn't say from the first."""  #80 (line in Coconut source)
    return _coconut_tail_call_of(Attr)(  #81 (line in Coconut source)
        _combine_styles(x.attrStyle, y.attrStyle),  #82 (line in Coconut source)
        _second_set(x.attrForeColor, y.attrForeColor),  #83 (line in Coconut source)
        _second_set(x.attrBackColor, y.attrBackColor),  #84 (line in Coconut source)
        _second_set(x.attrURL, y.attrURL))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #79 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def mergeWithDefault(attr: Attr, attrs: AttrMap) -> Attr:  #89 (line in Coconut source)
        """mergeWithDefault :: Attr -> AttrMap -> Attr -- what it doesn't say is from the map's default"""  #89 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #89 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(attr: Attr, attrs: AttrMap) -> None:  #89 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle) or _coconut.isinstance(attrs, _AttrMap):  #89 (line in Coconut source)
            pass  #89 (line in Coconut source)
        else:  #89 (line in Coconut source)
            _coconut.match_must_be_total(attrs)  #89 (line in Coconut source)

else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('2 attr, attrs', {"attr": 'Attr', "attrs": 'AttrMap', "return": 'Attr'})  #90 (line in Coconut source)
    def mergeWithDefault(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
        """mergeWithDefault :: Attr -> AttrMap -> Attr -- what it doesn't say is from the map's default"""  #89 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        if TYPE_CHECKING:  #89 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #89 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #92 (line in Coconut source)
                forced = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 2:  #92 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _ForceAttr):  #92 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _ForceAttr and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, _ForceAttr, '_ForceAttr', 1)  #92 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_9[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #92 (line in Coconut source)

                return forced  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #93 (line in Coconut source)
                forced = _coconut_sentinel  #93 (line in Coconut source)
            if _coconut_match_args_len == 2:  #93 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _ForceAttrAllowStyle):  #93 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #93 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_11[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #93 (line in Coconut source)

                return forced  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #94 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_sentinel  #94 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #94 (line in Coconut source)
                attr = _coconut_sentinel  #94 (line in Coconut source)
                default = _coconut_sentinel  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attr" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _AttrMap):  #94 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _AttrMap and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, _AttrMap, '_AttrMap', 2)  #94 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_13[0]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #94 (line in Coconut source)
                default = _coconut_match_set_name_default  #94 (line in Coconut source)

                return _coconut_tail_call_of(_combine)(default, attr)  #94 (line in Coconut source)



        if _coconut_match_check_0 is False:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mergeWithDefault:', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)




if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def attrMapLookup(name: AttrName, attrs: AttrMap) -> Attr:  #97 (line in Coconut source)
        """attrMapLookup :: AttrName -> AttrMap -> Attr"""  #97 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #97 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(name: AttrName, attrs: AttrMap) -> None:  #97 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #97 (line in Coconut source)
            pass  #97 (line in Coconut source)
        elif _coconut.isinstance(attrs, _AttrMap):  #97 (line in Coconut source)
            _coconut.match_unhandled(attrs)  #97 (line in Coconut source)
            if _coconut.isinstance(name, AttrName):  #97 (line in Coconut source)
                pass  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                _coconut.match_must_be_total(name)  #97 (line in Coconut source)
        else:  #97 (line in Coconut source)
            _coconut.match_must_be_total(attrs)  #97 (line in Coconut source)

else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('2 name, attrs', {"name": 'AttrName', "attrs": 'AttrMap', "return": 'Attr'})  #98 (line in Coconut source)
    def attrMapLookup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """attrMapLookup :: AttrName -> AttrMap -> Attr"""  #97 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #97 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        if not _coconut_match_check_1:  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #100 (line in Coconut source)
                forced = _coconut_sentinel  #100 (line in Coconut source)
            if _coconut_match_args_len == 2:  #100 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _ForceAttr):  #100 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _ForceAttr and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, _ForceAttr, '_ForceAttr', 1)  #100 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_15[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #100 (line in Coconut source)

                return forced  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #101 (line in Coconut source)
                name = _coconut_sentinel  #101 (line in Coconut source)
                forced = _coconut_sentinel  #101 (line in Coconut source)
                inner = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _ForceAttrAllowStyle):  #101 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #101 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_17[0]  #101 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_17[1]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_1 = True  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                name = _coconut_match_set_name_name  #101 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #101 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #101 (line in Coconut source)

                return _coconut_tail_call_of(forced._replace)(  #101 (line in Coconut source)
                    attrStyle=_combine_styles(forced.attrStyle, attrMapLookup(name, inner).attrStyle))  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_sentinel  #104 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #104 (line in Coconut source)
                _coconut_match_set_name_attrs = _coconut_sentinel  #104 (line in Coconut source)
                parts = _coconut_sentinel  #104 (line in Coconut source)
                default = _coconut_sentinel  #104 (line in Coconut source)
                attrs = _coconut_sentinel  #104 (line in Coconut source)
            if _coconut_match_args_len == 2:  #104 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #104 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #104 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, AttrName)) and (_coconut.isinstance(_coconut_match_temp_19, _AttrMap)):  #104 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is AttrName and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, AttrName, 'AttrName', 1)  #104 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _AttrMap and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, _AttrMap, '_AttrMap', 2)  #104 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #104 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_20[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_21[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_21[1]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #104 (line in Coconut source)
                default = _coconut_match_set_name_default  #104 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #104 (line in Coconut source)

                return reduce(  #104 (line in Coconut source)
                    _combine,  #105 (line in Coconut source)
                    [attrs[n] for size in range(1, len(parts) + 1) for n in [AttrName(parts[:size]),] if n in attrs],  #106 (line in Coconut source)
                    default)  #107 (line in Coconut source)



        if _coconut_match_check_1 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def attrMapLookup:', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def getDefaultAttr(attrs: AttrMap) -> Attr:  #111 (line in Coconut source)
        """getDefaultAttr :: AttrMap -> Attr"""  #111 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #111 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(attrs: AttrMap) -> None:  #111 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle) or _coconut.isinstance(attrs, _AttrMap):  #111 (line in Coconut source)
            pass  #111 (line in Coconut source)
        else:  #111 (line in Coconut source)
            _coconut.match_must_be_total(attrs)  #111 (line in Coconut source)

else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('1 attrs', {"attrs": 'AttrMap', "return": 'Attr'})  #112 (line in Coconut source)
    def getDefaultAttr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """getDefaultAttr :: AttrMap -> Attr"""  #111 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #111 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #111 (line in Coconut source)
        while True:  #111 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #111 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #111 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
            if not _coconut_match_check_2:  #114 (line in Coconut source)
                if TYPE_CHECKING:  #114 (line in Coconut source)
                    _coconut_match_set_name_forced = _coconut_sentinel  #114 (line in Coconut source)
                    forced = _coconut_sentinel  #114 (line in Coconut source)
                if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #114 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, _ForceAttr):  #114 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _ForceAttr and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, _ForceAttr, '_ForceAttr', 1)  #114 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #114 (line in Coconut source)
                            _coconut_match_set_name_forced = _coconut_match_temp_23[0]  #114 (line in Coconut source)
                            if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                _coconut_match_check_2 = True  #114 (line in Coconut source)
                if _coconut_match_check_2:  #114 (line in Coconut source)
                    forced = _coconut_match_set_name_forced  #114 (line in Coconut source)

                    return forced  #114 (line in Coconut source)

            if not _coconut_match_check_2:  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #115 (line in Coconut source)
                    inner = _coconut_sentinel  #115 (line in Coconut source)
                if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #115 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, _ForceAttrAllowStyle):  #115 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #115 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #115 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_25[1]  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_2 = True  #115 (line in Coconut source)
                if _coconut_match_check_2:  #115 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #115 (line in Coconut source)

                    try:  #115 (line in Coconut source)
                        _coconut_tre_check_0 = getDefaultAttr is _coconut_recursive_func_0  #115 (line in Coconut source)
                    except _coconut.NameError:  #115 (line in Coconut source)
                        _coconut_tre_check_0 = False  #115 (line in Coconut source)
                    if _coconut_tre_check_0:  #115 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(inner)  #115 (line in Coconut source)
                        continue  #115 (line in Coconut source)
                    else:  #115 (line in Coconut source)
                        return _coconut_tail_call_of(getDefaultAttr)(inner)  #115 (line in Coconut source)


            if not _coconut_match_check_2:  #116 (line in Coconut source)
                if TYPE_CHECKING:  #116 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_sentinel  #116 (line in Coconut source)
                    default = _coconut_sentinel  #116 (line in Coconut source)
                if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, _AttrMap):  #116 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _AttrMap and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, _AttrMap, '_AttrMap', 2)  #116 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #116 (line in Coconut source)
                            _coconut_match_set_name_default = _coconut_match_temp_27[0]  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_2 = True  #116 (line in Coconut source)
                if _coconut_match_check_2:  #116 (line in Coconut source)
                    default = _coconut_match_set_name_default  #116 (line in Coconut source)

                    return default  #116 (line in Coconut source)



            if _coconut_match_check_2 is False:  #111 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def getDefaultAttr:', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
            return None  #111 (line in Coconut source)

    _coconut_recursive_func_0 = getDefaultAttr  #111 (line in Coconut source)



if TYPE_CHECKING:  #119 (line in Coconut source)
    def setDefaultAttr(attr: Attr, attrs: AttrMap) -> AttrMap:  #119 (line in Coconut source)
        """setDefaultAttr :: Attr -> AttrMap -> AttrMap"""  #119 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #119 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(attr: Attr, attrs: AttrMap) -> None:  #119 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle) or _coconut.isinstance(attrs, _AttrMap):  #119 (line in Coconut source)
            pass  #119 (line in Coconut source)
        else:  #119 (line in Coconut source)
            _coconut.match_must_be_total(attrs)  #119 (line in Coconut source)

else:  #119 (line in Coconut source)
    @_coconut_match_params('2 attr, attrs', {"attr": 'Attr', "attrs": 'AttrMap', "return": 'AttrMap'})  #119 (line in Coconut source)
    def setDefaultAttr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """setDefaultAttr :: Attr -> AttrMap -> AttrMap"""  #119 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #119 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_3:  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #122 (line in Coconut source)
                forced = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 2:  #122 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _ForceAttr):  #122 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _ForceAttr and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, _ForceAttr, '_ForceAttr', 1)  #122 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_29[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_3 = True  #122 (line in Coconut source)
            if _coconut_match_check_3:  #122 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #122 (line in Coconut source)

                return _ForceAttr(forced)  #122 (line in Coconut source)

        if not _coconut_match_check_3:  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #123 (line in Coconut source)
                attr = _coconut_sentinel  #123 (line in Coconut source)
                forced = _coconut_sentinel  #123 (line in Coconut source)
                inner = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attr" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, _ForceAttrAllowStyle):  #123 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #123 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_31[0]  #123 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_31[1]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_3 = True  #123 (line in Coconut source)
            if _coconut_match_check_3:  #123 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #123 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #123 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #123 (line in Coconut source)

                return _ForceAttrAllowStyle(forced, setDefaultAttr(attr, inner))  #123 (line in Coconut source)

        if not _coconut_match_check_3:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_attrs = _coconut_sentinel  #124 (line in Coconut source)
                attr = _coconut_sentinel  #124 (line in Coconut source)
                attrs = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attr" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _AttrMap):  #124 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _AttrMap and _coconut.len(_coconut_match_temp_32) == 2 else _coconut_match_data_fields(_coconut_match_temp_32, _AttrMap, '_AttrMap', 2)  #124 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_33[1]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_3 = True  #124 (line in Coconut source)
            if _coconut_match_check_3:  #124 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #124 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #124 (line in Coconut source)

                return _AttrMap(attr, attrs)  #124 (line in Coconut source)



        if _coconut_match_check_3 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def setDefaultAttr:', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




if TYPE_CHECKING:  #127 (line in Coconut source)
    def applyAttrMappings(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, Attr])], attrs: AttrMap) -> AttrMap:  #127 (line in Coconut source)
        """applyAttrMappings :: [(AttrName, Attr)] -> AttrMap -> AttrMap -- over those that it has"""  #127 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #127 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, Attr])], attrs: AttrMap) -> None:  #127 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle) or _coconut.isinstance(attrs, _AttrMap):  #127 (line in Coconut source)
            pass  #127 (line in Coconut source)
        else:  #127 (line in Coconut source)
            _coconut.match_must_be_total(attrs)  #127 (line in Coconut source)

else:  #127 (line in Coconut source)
    @_coconut_match_params('2 pairs, attrs', {"pairs": '_coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, Attr])]', "attrs": 'AttrMap', "return": 'AttrMap'})  #127 (line in Coconut source)
    def applyAttrMappings(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """applyAttrMappings :: [(AttrName, Attr)] -> AttrMap -> AttrMap -- over those that it has"""  #127 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        if TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #127 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not _coconut_match_check_4:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #130 (line in Coconut source)
                forced = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 2:  #130 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, _ForceAttr):  #130 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is _ForceAttr and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, _ForceAttr, '_ForceAttr', 1)  #130 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_35[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_4 = True  #130 (line in Coconut source)
            if _coconut_match_check_4:  #130 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #130 (line in Coconut source)

                return _ForceAttr(forced)  #130 (line in Coconut source)

        if not _coconut_match_check_4:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_forced = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #131 (line in Coconut source)
                pairs = _coconut_sentinel  #131 (line in Coconut source)
                forced = _coconut_sentinel  #131 (line in Coconut source)
                inner = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pairs" not in _coconut_match_kwargs):  #131 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, _ForceAttrAllowStyle):  #131 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #131 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_37[0]  #131 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_37[1]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_4 = True  #131 (line in Coconut source)
            if _coconut_match_check_4:  #131 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #131 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #131 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #131 (line in Coconut source)

                return _ForceAttrAllowStyle(forced, applyAttrMappings(pairs, inner))  #131 (line in Coconut source)

        if not _coconut_match_check_4:  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_sentinel  #132 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #132 (line in Coconut source)
                _coconut_match_set_name_attrs = _coconut_sentinel  #132 (line in Coconut source)
                pairs = _coconut_sentinel  #132 (line in Coconut source)
                default = _coconut_sentinel  #132 (line in Coconut source)
                attrs = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pairs" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _AttrMap):  #132 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is _AttrMap and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, _AttrMap, '_AttrMap', 2)  #132 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_39[0]  #132 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_39[1]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_4 = True  #132 (line in Coconut source)
            if _coconut_match_check_4:  #132 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #132 (line in Coconut source)
                default = _coconut_match_set_name_default  #132 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #132 (line in Coconut source)

                return _AttrMap(default, attrs | dict(pairs))  #132 (line in Coconut source)



        if _coconut_match_check_4 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyAttrMappings:', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)




@_coconut_tco  #135 (line in Coconut source)
def mapAttrName(from_: AttrName, onto: AttrName, attrs: AttrMap) -> AttrMap:  #135 (line in Coconut source)
    """mapAttrName :: AttrName -> AttrName -> AttrMap -> AttrMap -- the second is what the first is"""  #136 (line in Coconut source)
    return _coconut_tail_call_of(applyAttrMappings)([(onto, attrMapLookup(from_, attrs)),], attrs)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAttrName)  #135 (line in Coconut source)


def mapAttrNames(names: _coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, AttrName])], attrs: AttrMap) -> AttrMap:  #140 (line in Coconut source)
    """mapAttrNames :: [(AttrName, AttrName)] -> AttrMap -> AttrMap"""  #141 (line in Coconut source)
    return reduce(lambda so_far, pair: mapAttrName(*pair, so_far), reversed(list(names)), attrs)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAttrNames)  #140 (line in Coconut source)


__all__ = [  #145 (line in Coconut source)
    "AttrName",  #146 (line in Coconut source)
    "AttrMap",  #147 (line in Coconut source)
    "attrName",  #148 (line in Coconut source)
    "attrNameComponents",  #149 (line in Coconut source)
    "attrMap",  #150 (line in Coconut source)
    "forceAttrMap",  #151 (line in Coconut source)
    "forceAttrMapAllowStyle",  #152 (line in Coconut source)
    "mergeWithDefault",  #153 (line in Coconut source)
    "attrMapLookup",  #154 (line in Coconut source)
    "getDefaultAttr",  #155 (line in Coconut source)
    "setDefaultAttr",  #156 (line in Coconut source)
    "applyAttrMappings",  #157 (line in Coconut source)
    "mapAttrName",  #158 (line in Coconut source)
    "mapAttrNames"]  #159 (line in Coconut source)
