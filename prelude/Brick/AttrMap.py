#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x17b2e5fa

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.Graphics.Vty.Attributes import Attr  #15 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import MaybeDefault  #15 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import SetTo  #15 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Style  #15 (line in Coconut source)
from prelude.base.deriving import deriving  #16 (line in Coconut source)
from prelude.base.deriving import Ord  #16 (line in Coconut source)
from prelude.base.deriving import Read  #16 (line in Coconut source)


if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_AttrName(_coconut.data_ops, _coconut.NamedTuple("AttrName", [("components", 'T.Tuple[str, ...]')])):  #20 (line in Coconut source)
        pass  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_data_fields_AttrName = _coconut.NamedTuple("AttrName", [("components", 'T.Tuple[str, ...]')])  #20 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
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
        return _coconut_tail_call_of(AttrName)(  #26 (line in Coconut source)
            self.components + other.components)  #27 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __add__(self, other: AttrName) -> AttrName:  #30 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #30 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('components',))  #30 (line in Coconut source)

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
if not TYPE_CHECKING: _coconut_union_AttrMap = _coconut.class_named(_coconut_py_str('AttrMap'))(_coconut_union_AttrMap)  #33 (line in Coconut source)
class _AttrMap(_coconut_union_AttrMap, _coconut.NamedTuple("_AttrMap", [("default", 'Attr'), ("attrs", 'T.Any')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('default', 'attrs')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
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
class _ForceAttr(_coconut_union_AttrMap, _coconut.NamedTuple("_ForceAttr", [("forced", 'Attr')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('forced',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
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
class _ForceAttrAllowStyle(_coconut_union_AttrMap, _coconut.NamedTuple("_ForceAttrAllowStyle", [("forced", 'Attr'), ("inner", 'AttrMap')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('forced', 'inner')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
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
    AttrMap: _coconut.typing.TypeAlias = _AttrMap | _ForceAttr | _ForceAttrAllowStyle  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_AttrMap.__union_variants__ = (_AttrMap, _ForceAttr, _ForceAttrAllowStyle)  #33 (line in Coconut source)
    _coconut_union_AttrMap.__union__ = _coconut_union_AttrMap  #33 (line in Coconut source)
    AttrMap = _coconut_union_AttrMap  #33 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def attrName(name: str) -> AttrName:  #42 (line in Coconut source)
    """attrName :: String -> AttrName -- with one part; join them with <>"""  #43 (line in Coconut source)
    return _coconut_tail_call_of(AttrName)((name,))  #44 (line in Coconut source)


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
def _combine_styles(  #67 (line in Coconut source)
    x: MaybeDefault[Style],  #68 (line in Coconut source)
    y: MaybeDefault[Style]  #69 (line in Coconut source)
    ) -> MaybeDefault[Style]:  #70 (line in Coconut source)
    _coconut_case_match_to_0 = (x, y)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #72 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #72 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #72 (line in Coconut source)
        if TYPE_CHECKING:  #72 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #72 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #72 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #72 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #72 (line in Coconut source)
            a = _coconut.unmatched  #72 (line in Coconut source)
            b = _coconut.unmatched  #72 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #72 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_0[0]  #72 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_0[1]  #72 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_2, SetTo if TYPE_CHECKING or _coconut_type(SetTo) is _coconut_type else _coconut_checkable(SetTo))) and (_coconut.isinstance(_coconut_match_temp_3, SetTo if TYPE_CHECKING or _coconut_type(SetTo) is _coconut_type else _coconut_checkable(SetTo))):  #72 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_2, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_0 is not None):  #72 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1[0]  #72 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_0[0]  #72 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #72 (line in Coconut source)
        if _coconut_case_match_check_0:  #72 (line in Coconut source)
            a = _coconut_match_set_name_a  #72 (line in Coconut source)
            b = _coconut_match_set_name_b  #72 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #72 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (SetTo(a), SetTo(b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #72 (line in Coconut source)
        return _coconut_tail_call_of(SetTo)(a | b)  #72 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #73 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #73 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0[1]  #73 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_4 or _coconut.isinstance(_coconut_match_temp_4, SetTo if TYPE_CHECKING or _coconut_type(SetTo) is _coconut_type else _coconut_checkable(SetTo))):  #73 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, SetTo, 'SetTo', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #73 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #73 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, SetTo(_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                assert _coconut.isinstance(y, SetTo)  #73 (line in Coconut source)
            return y  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[1], _coconut.unhandled_data_type(SetTo, 1)[0] or SetTo)  #74 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #74 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #74 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #74 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0[0]  #74 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_6 or _coconut.isinstance(_coconut_match_temp_6, SetTo if TYPE_CHECKING or _coconut_type(SetTo) is _coconut_type else _coconut_checkable(SetTo))):  #74 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, SetTo, 'SetTo', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #74 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #74 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (SetTo(_), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                assert _coconut.isinstance(x, SetTo)  #74 (line in Coconut source)
            return x  #74 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        assert not _coconut.isinstance(y, _coconut.unhandled_data_type(SetTo, 1)[0] or SetTo)  #75 (line in Coconut source)
    return y  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine_styles)  #67 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #78 (line in Coconut source)

def _second_set(x: MaybeDefault[_coconut_typevar_A_0], y: MaybeDefault[_coconut_typevar_A_0]) -> MaybeDefault[_coconut_typevar_A_0]:  #78 (line in Coconut source)
    return y if (isinstance)(y, SetTo) or not (isinstance)(x, SetTo) else x  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_second_set)  #78 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _combine(x: Attr, y: Attr) -> Attr:  #82 (line in Coconut source)
    """The second, with what it doesn't say from the first."""  #83 (line in Coconut source)
    return _coconut_tail_call_of(Attr)(  #84 (line in Coconut source)
        _combine_styles(x.attrStyle, y.attrStyle),  #85 (line in Coconut source)
        _second_set(x.attrForeColor, y.attrForeColor),  #86 (line in Coconut source)
        _second_set(x.attrBackColor, y.attrBackColor),  #87 (line in Coconut source)
        _second_set(x.attrURL, y.attrURL))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combine)  #82 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def mergeWithDefault(attr: Attr, attrs: AttrMap) -> Attr:  #92 (line in Coconut source)
        """mergeWithDefault :: Attr -> AttrMap -> Attr -- what it doesn't say is from the map's default"""  #92 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #92 (line in Coconut source)
            if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle) or _coconut.isinstance(attrs, _AttrMap):  #92 (line in Coconut source)
                pass  #92 (line in Coconut source)
            else:  #92 (line in Coconut source)
                _coconut.match_must_be_total(attrs)  #92 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr):  #95 (line in Coconut source)
            _coconut_case_forced_0 = attrs.forced  #95 (line in Coconut source)
            return _coconut_case_forced_0  #95 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #96 (line in Coconut source)
            _coconut_case_forced_1 = attrs.forced  #96 (line in Coconut source)
            return _coconut_case_forced_1  #96 (line in Coconut source)
        if _coconut.isinstance(attrs, _AttrMap):  #97 (line in Coconut source)
            default = attrs.default  #97 (line in Coconut source)
            return _combine(default, attr)  #97 (line in Coconut source)


        raise _coconut.NotImplementedError  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('2 attr, attrs', {"attr": 'Attr', "attrs": 'AttrMap', "return": 'Attr'})  #92 (line in Coconut source)
    def mergeWithDefault(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """mergeWithDefault :: Attr -> AttrMap -> Attr -- what it doesn't say is from the map's default"""  #92 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if _coconut_match_args_len == 2:  #95 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _ForceAttr):  #95 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _ForceAttr and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, _ForceAttr, '_ForceAttr', 1)  #95 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_9[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #95 (line in Coconut source)

                return forced  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if _coconut_match_args_len == 2:  #96 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _ForceAttrAllowStyle):  #96 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #96 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_11[0]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #96 (line in Coconut source)

                return forced  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attr" not in _coconut_match_kwargs):  #97 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_args[0]  #97 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _AttrMap):  #97 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _AttrMap and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, _AttrMap, '_AttrMap', 2)  #97 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_13[0]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #97 (line in Coconut source)
                default = _coconut_match_set_name_default  #97 (line in Coconut source)

                return _coconut_tail_call_of(_combine)(default, attr)  #97 (line in Coconut source)



        if _coconut_match_check_0 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mergeWithDefault', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




if TYPE_CHECKING:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def attrMapLookup(name: AttrName, attrs: AttrMap) -> Attr:  #100 (line in Coconut source)
        """attrMapLookup :: AttrName -> AttrMap -> Attr"""  #100 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #100 (line in Coconut source)
            if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #100 (line in Coconut source)
                pass  #100 (line in Coconut source)
            elif _coconut.isinstance(attrs, _AttrMap):  #100 (line in Coconut source)
                _coconut.match_unhandled(attrs)  #100 (line in Coconut source)
                if _coconut.isinstance(name, AttrName):  #100 (line in Coconut source)
                    pass  #100 (line in Coconut source)
                else:  #100 (line in Coconut source)
                    _coconut.match_must_be_total(name)  #100 (line in Coconut source)
            else:  #100 (line in Coconut source)
                _coconut.match_must_be_total(attrs)  #100 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr):  #103 (line in Coconut source)
            _coconut_case_forced_2 = attrs.forced  #103 (line in Coconut source)
            return _coconut_case_forced_2  #103 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #104 (line in Coconut source)
            _coconut_case_forced_3 = attrs.forced  #104 (line in Coconut source)
            inner = attrs.inner  #104 (line in Coconut source)
            return _coconut_case_forced_3._replace(  #104 (line in Coconut source)
                attrStyle=_combine_styles(_coconut_case_forced_3.attrStyle, attrMapLookup(name, inner).attrStyle))  #105 (line in Coconut source)
        if _coconut.isinstance(name, AttrName) and _coconut.isinstance(attrs, _AttrMap):  #107 (line in Coconut source)
            parts = name.components  #107 (line in Coconut source)
            default = attrs.default  #107 (line in Coconut source)
            _coconut_case_attrs_0 = attrs.attrs  #107 (line in Coconut source)
            return reduce(  #107 (line in Coconut source)
                _combine, [  #108 (line in Coconut source)
                    _coconut_case_attrs_0[n]  #110 (line in Coconut source)
                    for size in range(1, len(parts) + 1)  #111 (line in Coconut source)
                    for n in [AttrName(parts[:size]),]  #112 (line in Coconut source)
                    if n in _coconut_case_attrs_0], default)  #113 (line in Coconut source)


        raise _coconut.NotImplementedError  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    @_coconut_match_params('2 name, attrs', {"name": 'AttrName', "attrs": 'AttrMap', "return": 'Attr'})  #100 (line in Coconut source)
    def attrMapLookup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
        """attrMapLookup :: AttrName -> AttrMap -> Attr"""  #100 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        if not _coconut_match_check_1:  #103 (line in Coconut source)
            if _coconut_match_args_len == 2:  #103 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _ForceAttr):  #103 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _ForceAttr and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, _ForceAttr, '_ForceAttr', 1)  #103 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_15[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #103 (line in Coconut source)

                return forced  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #104 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #104 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _ForceAttrAllowStyle):  #104 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #104 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_17[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_17[1]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                name = _coconut_match_set_name_name  #104 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #104 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #104 (line in Coconut source)

                return _coconut_tail_call_of(forced._replace)(  #104 (line in Coconut source)
                    attrStyle=_combine_styles(forced.attrStyle, attrMapLookup(name, inner).attrStyle))  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            if _coconut_match_args_len == 2:  #107 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #107 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, AttrName if TYPE_CHECKING or _coconut_type(AttrName) is _coconut_type else _coconut_checkable(AttrName))) and (_coconut.isinstance(_coconut_match_temp_19, _AttrMap)):  #107 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_18, AttrName, 'AttrName', 1)  #107 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _AttrMap and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, _AttrMap, '_AttrMap', 2)  #107 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #107 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_20[0]  #107 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_21[0]  #107 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_21[1]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #107 (line in Coconut source)
                default = _coconut_match_set_name_default  #107 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #107 (line in Coconut source)

                return reduce(  #107 (line in Coconut source)
                    _combine, [  #108 (line in Coconut source)
                        attrs[n]  #110 (line in Coconut source)
                        for size in range(1, len(parts) + 1)  #111 (line in Coconut source)
                        for n in [AttrName(parts[:size]),]  #112 (line in Coconut source)
                        if n in attrs],  #113 (line in Coconut source)
                    default)  #115 (line in Coconut source)



        if _coconut_match_check_1 is False:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def attrMapLookup', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)




if TYPE_CHECKING:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def getDefaultAttr(attrs: AttrMap) -> Attr:  #119 (line in Coconut source)
        """getDefaultAttr :: AttrMap -> Attr"""  #119 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #119 (line in Coconut source)
            if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle) or _coconut.isinstance(attrs, _AttrMap):  #119 (line in Coconut source)
                pass  #119 (line in Coconut source)
            else:  #119 (line in Coconut source)
                _coconut.match_must_be_total(attrs)  #119 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr):  #122 (line in Coconut source)
            forced = attrs.forced  #122 (line in Coconut source)
            return forced  #122 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #123 (line in Coconut source)
            inner = attrs.inner  #123 (line in Coconut source)
            return getDefaultAttr(inner)  #123 (line in Coconut source)
        if _coconut.isinstance(attrs, _AttrMap):  #124 (line in Coconut source)
            default = attrs.default  #124 (line in Coconut source)
            return default  #124 (line in Coconut source)


        raise _coconut.NotImplementedError  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('1 attrs', {"attrs": 'AttrMap', "return": 'Attr'})  #119 (line in Coconut source)
    def getDefaultAttr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """getDefaultAttr :: AttrMap -> Attr"""  #119 (line in Coconut source)
        while True:  #119 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #119 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
            if not _coconut_match_check_2:  #122 (line in Coconut source)
                if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #122 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, _ForceAttr):  #122 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _ForceAttr and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, _ForceAttr, '_ForceAttr', 1)  #122 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #122 (line in Coconut source)
                            _coconut_match_set_name_forced = _coconut_match_temp_23[0]  #122 (line in Coconut source)
                            if not _coconut_match_kwargs:  #122 (line in Coconut source)
                                _coconut_match_check_2 = True  #122 (line in Coconut source)
                if _coconut_match_check_2:  #122 (line in Coconut source)
                    forced = _coconut_match_set_name_forced  #122 (line in Coconut source)

                    return forced  #122 (line in Coconut source)

            if not _coconut_match_check_2:  #123 (line in Coconut source)
                if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #123 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, _ForceAttrAllowStyle):  #123 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #123 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #123 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_25[1]  #123 (line in Coconut source)
                            if not _coconut_match_kwargs:  #123 (line in Coconut source)
                                _coconut_match_check_2 = True  #123 (line in Coconut source)
                if _coconut_match_check_2:  #123 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #123 (line in Coconut source)

                    try:  #123 (line in Coconut source)
                        _coconut_tre_check_0 = getDefaultAttr is _coconut_recursive_func_0  #123 (line in Coconut source)
                    except _coconut.NameError:  #123 (line in Coconut source)
                        _coconut_tre_check_0 = False  #123 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #123 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (inner,), {}  #123 (line in Coconut source)
                        continue  #123 (line in Coconut source)
                    else:  #123 (line in Coconut source)
                        return _coconut_tail_call_of(getDefaultAttr)(inner)  #123 (line in Coconut source)


            if not _coconut_match_check_2:  #124 (line in Coconut source)
                if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #124 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, _AttrMap):  #124 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _AttrMap and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, _AttrMap, '_AttrMap', 2)  #124 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #124 (line in Coconut source)
                            _coconut_match_set_name_default = _coconut_match_temp_27[0]  #124 (line in Coconut source)
                            if not _coconut_match_kwargs:  #124 (line in Coconut source)
                                _coconut_match_check_2 = True  #124 (line in Coconut source)
                if _coconut_match_check_2:  #124 (line in Coconut source)
                    default = _coconut_match_set_name_default  #124 (line in Coconut source)

                    return default  #124 (line in Coconut source)



            if _coconut_match_check_2 is False:  #119 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def getDefaultAttr', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)
            return None  #119 (line in Coconut source)

    _coconut_recursive_func_0 = getDefaultAttr  #119 (line in Coconut source)



if TYPE_CHECKING:  #127 (line in Coconut source)
    def setDefaultAttr(attr: Attr, attrs: AttrMap) -> AttrMap:  #127 (line in Coconut source)
        """setDefaultAttr :: Attr -> AttrMap -> AttrMap"""  #127 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #127 (line in Coconut source)
            if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle) or _coconut.isinstance(attrs, _AttrMap):  #127 (line in Coconut source)
                pass  #127 (line in Coconut source)
            else:  #127 (line in Coconut source)
                _coconut.match_must_be_total(attrs)  #127 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr):  #130 (line in Coconut source)
            _coconut_case_forced_4 = attrs.forced  #130 (line in Coconut source)
            return _ForceAttr(_coconut_case_forced_4)  #130 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #131 (line in Coconut source)
            _coconut_case_forced_5 = attrs.forced  #131 (line in Coconut source)
            inner = attrs.inner  #131 (line in Coconut source)
            return _ForceAttrAllowStyle(  #131 (line in Coconut source)
                _coconut_case_forced_5, setDefaultAttr(attr, inner))  #132 (line in Coconut source)
        if _coconut.isinstance(attrs, _AttrMap):  #134 (line in Coconut source)
            _coconut_case_attrs_1 = attrs.attrs  #134 (line in Coconut source)
            return _AttrMap(attr, _coconut_case_attrs_1)  #134 (line in Coconut source)


        raise _coconut.NotImplementedError  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_match_params('2 attr, attrs', {"attr": 'Attr', "attrs": 'AttrMap', "return": 'AttrMap'})  #127 (line in Coconut source)
    def setDefaultAttr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """setDefaultAttr :: Attr -> AttrMap -> AttrMap"""  #127 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not _coconut_match_check_3:  #130 (line in Coconut source)
            if _coconut_match_args_len == 2:  #130 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _ForceAttr):  #130 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _ForceAttr and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, _ForceAttr, '_ForceAttr', 1)  #130 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_29[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_3 = True  #130 (line in Coconut source)
            if _coconut_match_check_3:  #130 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #130 (line in Coconut source)

                return _ForceAttr(forced)  #130 (line in Coconut source)

        if not _coconut_match_check_3:  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attr" not in _coconut_match_kwargs):  #131 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, _ForceAttrAllowStyle):  #131 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #131 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_31[0]  #131 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_31[1]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_3 = True  #131 (line in Coconut source)
            if _coconut_match_check_3:  #131 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #131 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #131 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #131 (line in Coconut source)

                return _ForceAttrAllowStyle(  #131 (line in Coconut source)
                    forced, setDefaultAttr(attr, inner))  #132 (line in Coconut source)

        if not _coconut_match_check_3:  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attr" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _AttrMap):  #134 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _AttrMap and _coconut.len(_coconut_match_temp_32) == 2 else _coconut_match_data_fields(_coconut_match_temp_32, _AttrMap, '_AttrMap', 2)  #134 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_33[1]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_3 = True  #134 (line in Coconut source)
            if _coconut_match_check_3:  #134 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #134 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #134 (line in Coconut source)

                return _AttrMap(attr, attrs)  #134 (line in Coconut source)



        if _coconut_match_check_3 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def setDefaultAttr', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)




if TYPE_CHECKING:  #137 (line in Coconut source)
    def applyAttrMappings(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, Attr])], attrs: AttrMap) -> AttrMap:  #137 (line in Coconut source)
        """applyAttrMappings :: [(AttrName, Attr)] -> AttrMap -> AttrMap -- over those that it has"""  #137 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #137 (line in Coconut source)
            if _coconut.isinstance(attrs, _ForceAttr) or _coconut.isinstance(attrs, _ForceAttrAllowStyle) or _coconut.isinstance(attrs, _AttrMap):  #137 (line in Coconut source)
                pass  #137 (line in Coconut source)
            else:  #137 (line in Coconut source)
                _coconut.match_must_be_total(attrs)  #137 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttr):  #140 (line in Coconut source)
            _coconut_case_forced_6 = attrs.forced  #140 (line in Coconut source)
            return _ForceAttr(_coconut_case_forced_6)  #140 (line in Coconut source)
        if _coconut.isinstance(attrs, _ForceAttrAllowStyle):  #141 (line in Coconut source)
            _coconut_case_forced_7 = attrs.forced  #141 (line in Coconut source)
            inner = attrs.inner  #141 (line in Coconut source)
            return _ForceAttrAllowStyle(  #141 (line in Coconut source)
                _coconut_case_forced_7, applyAttrMappings(pairs, inner))  #142 (line in Coconut source)
        if _coconut.isinstance(attrs, _AttrMap):  #144 (line in Coconut source)
            default = attrs.default  #144 (line in Coconut source)
            _coconut_case_attrs_2 = attrs.attrs  #144 (line in Coconut source)
            return _AttrMap(default, _coconut_case_attrs_2 | dict(pairs))  #144 (line in Coconut source)


        raise _coconut.NotImplementedError  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    @_coconut_match_params('2 pairs, attrs', {"pairs": '_coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, Attr])]', "attrs": 'AttrMap', "return": 'AttrMap'})  #137 (line in Coconut source)
    def applyAttrMappings(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
        """applyAttrMappings :: [(AttrName, Attr)] -> AttrMap -> AttrMap -- over those that it has"""  #137 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #137 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
        if not _coconut_match_check_4:  #140 (line in Coconut source)
            if _coconut_match_args_len == 2:  #140 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, _ForceAttr):  #140 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is _ForceAttr and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, _ForceAttr, '_ForceAttr', 1)  #140 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_35[0]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_4 = True  #140 (line in Coconut source)
            if _coconut_match_check_4:  #140 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #140 (line in Coconut source)

                return _ForceAttr(forced)  #140 (line in Coconut source)

        if not _coconut_match_check_4:  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pairs" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_args[0]  #141 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, _ForceAttrAllowStyle):  #141 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is _ForceAttrAllowStyle and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, _ForceAttrAllowStyle, '_ForceAttrAllowStyle', 2)  #141 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_forced = _coconut_match_temp_37[0]  #141 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_37[1]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_4 = True  #141 (line in Coconut source)
            if _coconut_match_check_4:  #141 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #141 (line in Coconut source)
                forced = _coconut_match_set_name_forced  #141 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #141 (line in Coconut source)

                return _ForceAttrAllowStyle(  #141 (line in Coconut source)
                    forced, applyAttrMappings(pairs, inner))  #142 (line in Coconut source)

        if not _coconut_match_check_4:  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pairs" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_args[0]  #144 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _AttrMap):  #144 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is _AttrMap and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, _AttrMap, '_AttrMap', 2)  #144 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_39[0]  #144 (line in Coconut source)
                        _coconut_match_set_name_attrs = _coconut_match_temp_39[1]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_4 = True  #144 (line in Coconut source)
            if _coconut_match_check_4:  #144 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #144 (line in Coconut source)
                default = _coconut_match_set_name_default  #144 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #144 (line in Coconut source)

                return _AttrMap(default, attrs | dict(pairs))  #144 (line in Coconut source)



        if _coconut_match_check_4 is False:  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyAttrMappings', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)




@_coconut_tco  #147 (line in Coconut source)
def mapAttrName(from_: AttrName, onto: AttrName, attrs: AttrMap) -> AttrMap:  #147 (line in Coconut source)
    """mapAttrName :: AttrName -> AttrName -> AttrMap -> AttrMap -- the second is what the first is"""  #148 (line in Coconut source)
    return _coconut_tail_call_of(applyAttrMappings)([(onto, attrMapLookup(from_, attrs)),], attrs)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAttrName)  #147 (line in Coconut source)


def mapAttrNames(names: _coconut.typing.Iterable[(_coconut.typing.Tuple[AttrName, AttrName])], attrs: AttrMap) -> AttrMap:  #152 (line in Coconut source)
    """mapAttrNames :: [(AttrName, AttrName)] -> AttrMap -> AttrMap"""  #153 (line in Coconut source)
    return reduce(lambda so_far, pair: mapAttrName(*pair, so_far), reversed(list(names)), attrs)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAttrNames)  #152 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "AttrName",  #158 (line in Coconut source)
    "AttrMap",  #159 (line in Coconut source)
    "attrName",  #160 (line in Coconut source)
    "attrNameComponents",  #161 (line in Coconut source)
    "attrMap",  #162 (line in Coconut source)
    "forceAttrMap",  #163 (line in Coconut source)
    "forceAttrMapAllowStyle",  #164 (line in Coconut source)
    "mergeWithDefault",  #165 (line in Coconut source)
    "attrMapLookup",  #166 (line in Coconut source)
    "getDefaultAttr",  #167 (line in Coconut source)
    "setDefaultAttr",  #168 (line in Coconut source)
    "applyAttrMappings",  #169 (line in Coconut source)
    "mapAttrName",  #170 (line in Coconut source)
    "mapAttrNames"]  #171 (line in Coconut source)
