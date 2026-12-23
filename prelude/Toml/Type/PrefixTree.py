#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x15d9577c

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Toml/Type/PrefixTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Type.PrefixTree (the tomland package): maps from Keys, which keep what
their keys start with only once.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.base.types import error  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Toml.Type.Key import Diff  #9 (line in Coconut source)
from prelude.Toml.Type.Key import Equal  #9 (line in Coconut source)
from prelude.Toml.Type.Key import FstIsPref  #9 (line in Coconut source)
from prelude.Toml.Type.Key import Key  #9 (line in Coconut source)
from prelude.Toml.Type.Key import NoPrefix  #9 (line in Coconut source)
from prelude.Toml.Type.Key import Piece  #9 (line in Coconut source)
from prelude.Toml.Type.Key import Prefix  #9 (line in Coconut source)
from prelude.Toml.Type.Key import SndIsPref  #9 (line in Coconut source)
from prelude.Toml.Type.Key import keysDiff  #9 (line in Coconut source)


#: type PrefixMap a = HashMap Piece (PrefixTree a)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    PrefixMap = _coconut.TypeAliasType("PrefixMap", 'T.Mapping[Piece, PrefixTree[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    PrefixMap = _coconut_type_alias('PrefixMap', 'T.Mapping[Piece, PrefixTree[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #13 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #16 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_PrefixTree: 'PrefixTree[_coconut.typing.Any]'  #16 (line in Coconut source)
class _coconut_union_PrefixTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #16 (line in Coconut source)
    """
    data PrefixTree a = Leaf Key a | Branch Prefix (Maybe a) (PrefixMap a)
    -- a Branch has a value at a key, if there is one, and others whose keys
    --  start with it
    """  #21 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_PrefixTree[_coconut.typing.Any]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PrefixTree[_coconut.typing.Any]]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Branch')  #16 (line in Coconut source)

    def __mappend__(self: _coconut.typing.Union[Leaf[_coconut_typevar_A_1], Branch[_coconut_typevar_A_1]], other: PrefixTree[_coconut_typevar_A_1]) -> PrefixTree[_coconut_typevar_A_1]:  # pyright: ignore[reportGeneralTypeIssues]  #26 (line in Coconut source)
        return reduce(lambda tree, item: insertT(item[0], item[1], tree), toListT(other), self)  #27 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #16 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PrefixTree'))(_coconut_union_PrefixTree)  #16 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.typing.Tuple['Key', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #22 (line in Coconut source)
        __match_args__ = ('key', 'value')  #22 (line in Coconut source)
        def __new__(cls, key: 'Key', value: '_coconut_typevar_A_1'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def key(self) -> 'Key':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_1':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.typing.NamedTuple("Leaf", [("key", 'Key'), ("value", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class Leaf(_coconut_union_PrefixTree[_coconut_typevar_A_1], _coconut_data_fields_Leaf[_coconut_typevar_A_1], _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('key', 'value')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        key: Key  #22 (line in Coconut source)
        value: _coconut_typevar_A_1  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #22 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut.typing.Tuple['Prefix', 'Maybe[_coconut_typevar_A_1]', 'T.Mapping[Piece, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #23 (line in Coconut source)
        __match_args__ = ('prefix', 'value', 'children')  #23 (line in Coconut source)
        def __new__(cls, prefix: 'Prefix', value: 'Maybe[_coconut_typevar_A_1]', children: 'T.Mapping[Piece, T.Any]'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def prefix(self) -> 'Prefix':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def value(self) -> 'Maybe[_coconut_typevar_A_1]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def children(self) -> 'T.Mapping[Piece, T.Any]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut.typing.NamedTuple("Branch", [("prefix", 'Prefix'), ("value", 'Maybe[_coconut_typevar_A_1]'), ("children", 'T.Mapping[Piece, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class Branch(_coconut_union_PrefixTree[_coconut_typevar_A_1], _coconut_data_fields_Branch[_coconut_typevar_A_1], _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('prefix', 'value', 'children')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        prefix: Prefix  #23 (line in Coconut source)
        value: Maybe[_coconut_typevar_A_1]  #23 (line in Coconut source)
        children: T.Mapping[Piece, T.Any]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix, value, children,) = _coconut.data_field_getters(3)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix', 'value', 'children'))  #23 (line in Coconut source)

if TYPE_CHECKING:  #16 (line in Coconut source)
    PrefixTree = _coconut.typing.Union[Leaf[_coconut_typevar_A_1], Branch[_coconut_typevar_A_1]]  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_PrefixTree.__union_variants__ = (Leaf, Branch)  #16 (line in Coconut source)
    _coconut_union_PrefixTree.__union__ = _coconut_union_PrefixTree  #16 (line in Coconut source)
    PrefixTree = _coconut_union_PrefixTree  #16 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #30 (line in Coconut source)

def singleT(key: Key, x: _coconut_typevar_A_2) -> PrefixTree[_coconut_typevar_A_2]:  #30 (line in Coconut source)
    """
    singleT :: Key -> a -> PrefixTree a
    """  #33 (line in Coconut source)
    return Leaf(key, x)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleT)  #30 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #37 (line in Coconut source)

@_coconut_tco  #37 (line in Coconut source)
def single(key: Key, x: _coconut_typevar_A_3) -> PrefixMap[_coconut_typevar_A_3]:  #37 (line in Coconut source)
    """
    single :: Key -> a -> PrefixMap a
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({key.unKey[0]: Leaf(key, x)})  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #37 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #44 (line in Coconut source)
    def addPrefixT(prefix: Prefix, tree: PrefixTree[_coconut_typevar_A_4]) -> PrefixTree[_coconut_typevar_A_4]:  #44 (line in Coconut source)
        """
    addPrefixT :: Prefix -> PrefixTree a -> PrefixTree a
    """  #44 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #44 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(prefix: Prefix, tree: PrefixTree[_coconut_typevar_A_4]) -> None:  #44 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf) or _coconut.isinstance(tree, Branch):  #44 (line in Coconut source)
            pass  #44 (line in Coconut source)
        else:  #44 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #44 (line in Coconut source)

else:  #44 (line in Coconut source)
    @_coconut_match_params('2 prefix, tree', {"prefix": 'Prefix'})  #44 (line in Coconut source)
    def addPrefixT(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """
    addPrefixT :: Prefix -> PrefixTree a -> PrefixTree a
    """  #44 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        if TYPE_CHECKING:  #44 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #44 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_sentinel  #49 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #49 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #49 (line in Coconut source)
                prefix = _coconut_sentinel  #49 (line in Coconut source)
                k = _coconut_sentinel  #49 (line in Coconut source)
                x = _coconut_sentinel  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefix" not in _coconut_match_kwargs):  #49 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[0]  #49 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Leaf):  #49 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Leaf and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Leaf, 'Leaf', 2)  #49 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_1[0]  #49 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[1]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #49 (line in Coconut source)
                k = _coconut_match_set_name_k  #49 (line in Coconut source)
                x = _coconut_match_set_name_x  #49 (line in Coconut source)

                return Leaf(prefix.__mappend__(k), x)  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #50 (line in Coconut source)
                prefix = _coconut_sentinel  #50 (line in Coconut source)
                k = _coconut_sentinel  #50 (line in Coconut source)
                x = _coconut_sentinel  #50 (line in Coconut source)
                children = _coconut_sentinel  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefix" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[0]  #50 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Branch):  #50 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Branch and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, Branch, 'Branch', 3)  #50 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #50 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_3[0]  #50 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[1]  #50 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_3[2]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #50 (line in Coconut source)
                k = _coconut_match_set_name_k  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)
                children = _coconut_match_set_name_children  #50 (line in Coconut source)

                return Branch(prefix.__mappend__(k), x, children)  #50 (line in Coconut source)



        if _coconut_match_check_0 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addPrefixT[A]:', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




if TYPE_CHECKING:  #53 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #53 (line in Coconut source)
    def _with_prefix(k: Key, tree: PrefixTree[_coconut_typevar_A_5]) -> PrefixTree[_coconut_typevar_A_5]:  #53 (line in Coconut source)
        """tree, whose key is known to be this instead."""  #53 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #53 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(k: Key, tree: PrefixTree[_coconut_typevar_A_5]) -> None:  #53 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf) or _coconut.isinstance(tree, Branch):  #53 (line in Coconut source)
            pass  #53 (line in Coconut source)
        else:  #53 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #53 (line in Coconut source)

else:  #53 (line in Coconut source)
    @_coconut_match_params('2 k, tree', {"k": 'Key'})  #53 (line in Coconut source)
    def _with_prefix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
        """tree, whose key is known to be this instead."""  #53 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #53 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        if not _coconut_match_check_1:  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #56 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #56 (line in Coconut source)
                k = _coconut_sentinel  #56 (line in Coconut source)
                x = _coconut_sentinel  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("k" not in _coconut_match_kwargs):  #56 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #56 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Leaf):  #56 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Leaf and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Leaf, 'Leaf', 2)  #56 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #56 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                k = _coconut_match_set_name_k  #56 (line in Coconut source)
                x = _coconut_match_set_name_x  #56 (line in Coconut source)

                return Leaf(k, x)  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #57 (line in Coconut source)
                k = _coconut_sentinel  #57 (line in Coconut source)
                x = _coconut_sentinel  #57 (line in Coconut source)
                children = _coconut_sentinel  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("k" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #57 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Branch):  #57 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Branch and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, Branch, 'Branch', 3)  #57 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #57 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[1]  #57 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_7[2]  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)
                k = _coconut_match_set_name_k  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)
                children = _coconut_match_set_name_children  #57 (line in Coconut source)

                return Branch(k, x, children)  #57 (line in Coconut source)



        if _coconut_match_check_1 is False:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_prefix[A]:', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)




if TYPE_CHECKING:  #60 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #60 (line in Coconut source)
    def _own(tree: PrefixTree[_coconut_typevar_A_6]) -> (_coconut.typing.Tuple[Key, Maybe[_coconut_typevar_A_6]]):  #60 (line in Coconut source)
        """The key of a tree, and its value there."""  #60 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #60 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(tree: PrefixTree[_coconut_typevar_A_6]) -> None:  #60 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf) or _coconut.isinstance(tree, Branch):  #60 (line in Coconut source)
            pass  #60 (line in Coconut source)
        else:  #60 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #60 (line in Coconut source)

else:  #60 (line in Coconut source)
    @_coconut_match_params('1 tree')  #60 (line in Coconut source)
    def _own(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        """The key of a tree, and its value there."""  #60 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #60 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not _coconut_match_check_2:  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #63 (line in Coconut source)
                k = _coconut_sentinel  #63 (line in Coconut source)
                x = _coconut_sentinel  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Leaf):  #63 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Leaf and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Leaf, 'Leaf', 2)  #63 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_9[0]  #63 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[1]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_2 = True  #63 (line in Coconut source)
            if _coconut_match_check_2:  #63 (line in Coconut source)
                k = _coconut_match_set_name_k  #63 (line in Coconut source)
                x = _coconut_match_set_name_x  #63 (line in Coconut source)

                return (k, Just(x))  #63 (line in Coconut source)

        if not _coconut_match_check_2:  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #64 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #64 (line in Coconut source)
                k = _coconut_sentinel  #64 (line in Coconut source)
                x = _coconut_sentinel  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Branch):  #64 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Branch and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, Branch, 'Branch', 3)  #64 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_11[0]  #64 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[1]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_2 = True  #64 (line in Coconut source)
            if _coconut_match_check_2:  #64 (line in Coconut source)
                k = _coconut_match_set_name_k  #64 (line in Coconut source)
                x = _coconut_match_set_name_x  #64 (line in Coconut source)

                return (k, x)  #64 (line in Coconut source)



        if _coconut_match_check_2 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _own[A]:', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def insertT(key: Key, x: _coconut_typevar_A_7, tree: PrefixTree[_coconut_typevar_A_7]) -> PrefixTree[_coconut_typevar_A_7]:  #67 (line in Coconut source)
    """
    insertT :: Key -> a -> PrefixTree a -> PrefixTree a
    """  #70 (line in Coconut source)
    own, _ = _own(tree)  #71 (line in Coconut source)
    children = tree.children if (isinstance)(tree, Branch) else frozendict()  #72 (line in Coconut source)
    _coconut_case_match_to_0 = keysDiff(own, key)  #73 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #74 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Equal):  #74 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Equal, 'Equal', 0)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #74 (line in Coconut source)
            _coconut_case_match_check_0 = True  #74 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
        return Leaf(key, x) if (isinstance)(tree, Leaf) else Branch(key, Just(x), children)  #74 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #75 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, NoPrefix):  #75 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, NoPrefix, 'NoPrefix', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #75 (line in Coconut source)
                _coconut_case_match_check_0 = True  #75 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
            return _coconut_tail_call_of(error)("insertT: the keys must start with the same piece")  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #76 (line in Coconut source)
            rest = _coconut_sentinel  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FstIsPref):  #76 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, FstIsPref, 'FstIsPref', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #76 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_14[0]  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_0:  #76 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
            return Branch(own, _own(tree)[1], insert(rest, x, children))  #76 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
        if TYPE_CHECKING:  #77 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #77 (line in Coconut source)
            rest = _coconut_sentinel  #77 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SndIsPref):  #77 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_0, SndIsPref, 'SndIsPref', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #77 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_15[0]  #77 (line in Coconut source)
                _coconut_case_match_check_0 = True  #77 (line in Coconut source)
        if _coconut_case_match_check_0:  #77 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #77 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #77 (line in Coconut source)
            return Branch(key, Just(x), frozendict({rest.unKey[0]: _with_prefix(rest, tree)}))  #77 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #78 (line in Coconut source)
            _coconut_match_set_name_prefix = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_match_set_name_new = _coconut_sentinel  #78 (line in Coconut source)
            prefix = _coconut_sentinel  #78 (line in Coconut source)
            rest = _coconut_sentinel  #78 (line in Coconut source)
            new = _coconut_sentinel  #78 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Diff):  #78 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Diff, 'Diff', 3)  # type: _coconut_matched_fields  #78 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #78 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_temp_16[0]  #78 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #78 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_16[2]  #78 (line in Coconut source)
                _coconut_case_match_check_0 = True  #78 (line in Coconut source)
        if _coconut_case_match_check_0:  #78 (line in Coconut source)
            prefix = _coconut_match_set_name_prefix  #78 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #78 (line in Coconut source)
            new = _coconut_match_set_name_new  #78 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
            return Branch(  #78 (line in Coconut source)
                prefix, nothing, frozendict({rest.unKey[0]: _with_prefix(rest, tree), new.unKey[0]: Leaf(new, x)}))  #79 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Equal, 0)[0] or Equal) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(NoPrefix, 0)[0] or NoPrefix) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(FstIsPref, 1)[0] or FstIsPref) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(SndIsPref, 1)[0] or SndIsPref) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Diff, 3)[0] or Diff):  #73 (line in Coconut source)
                _coconut.match_already_handled()  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #73 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #73 (line in Coconut source)

    raise _coconut_MatchError('return match keysDiff(own, key):', _coconut_case_match_to_0)  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertT)  #67 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def insert(key: Key, x: _coconut_typevar_A_8, trees: PrefixMap[_coconut_typevar_A_8]) -> PrefixMap[_coconut_typevar_A_8]:  #83 (line in Coconut source)
    """
    insert :: Key -> a -> PrefixMap a -> PrefixMap a
    """  #86 (line in Coconut source)
    _coconut_where_first_0 = key.unKey[0]  #88 (line in Coconut source)


    return _coconut_tail_call_of(frozendict)({**trees, _coconut_where_first_0: insertT(key, x, trees[_coconut_where_first_0]) if _coconut_where_first_0 in trees else Leaf(key, x)})  #87 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #83 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def lookupT(key: Key, tree: PrefixTree[_coconut_typevar_A_9]) -> Maybe[_coconut_typevar_A_9]:  #91 (line in Coconut source)
    """
    lookupT :: Key -> PrefixTree a -> Maybe a
    """  #94 (line in Coconut source)
    _coconut_case_match_to_1 = keysDiff(_own(tree)[0], key)  #95 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #96 (line in Coconut source)
    if TYPE_CHECKING:  #96 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #96 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Equal):  #96 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_1, Equal, 'Equal', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #96 (line in Coconut source)
            _coconut_case_match_check_1 = True  #96 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #96 (line in Coconut source)
        return _own(tree)[1]  #96 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #97 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #97 (line in Coconut source)
            rest = _coconut_sentinel  #97 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, FstIsPref):  #97 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_1, FstIsPref, 'FstIsPref', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #97 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_18[0]  #97 (line in Coconut source)
                _coconut_case_match_check_1 = True  #97 (line in Coconut source)
        if _coconut_case_match_check_1:  #97 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #97 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #97 (line in Coconut source)
            if (isinstance)(tree, Branch):  #97 (line in Coconut source)
                return _coconut_tail_call_of(lookup)(rest, tree.children)  #97 (line in Coconut source)
            return nothing  #97 (line in Coconut source)
    return nothing  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupT)  #91 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def lookup(key: Key, trees: PrefixMap[_coconut_typevar_A_10]) -> Maybe[_coconut_typevar_A_10]:  #101 (line in Coconut source)
    """
    lookup :: Key -> PrefixMap a -> Maybe a
    """  #104 (line in Coconut source)
    if key.unKey[0] in trees:  #105 (line in Coconut source)
        return _coconut_tail_call_of(lookupT)(key, trees[key.unKey[0]])  #105 (line in Coconut source)
    return nothing  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #101 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #108 (line in Coconut source)

def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[Key, _coconut_typevar_A_11])]) -> PrefixMap[_coconut_typevar_A_11]:  #108 (line in Coconut source)
    """
    fromList :: [(Key, a)] -> PrefixMap a
    """  #111 (line in Coconut source)
    return reduce(lambda trees, item: insert(item[0], item[1], trees), items, frozendict())  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #108 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #115 (line in Coconut source)
    def toListT(tree: PrefixTree[_coconut_typevar_A_12]) -> T.List[(_coconut.typing.Tuple[Key, _coconut_typevar_A_12])]:  #115 (line in Coconut source)
        """
    toListT :: PrefixTree a -> [(Key, a)]
    """  #115 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #115 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(tree: PrefixTree[_coconut_typevar_A_12]) -> None:  #115 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf) or _coconut.isinstance(tree, Branch):  #115 (line in Coconut source)
            pass  #115 (line in Coconut source)
        else:  #115 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #115 (line in Coconut source)

else:  #115 (line in Coconut source)
    @_coconut_match_params('1 tree')  #115 (line in Coconut source)
    def toListT(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
        """
    toListT :: PrefixTree a -> [(Key, a)]
    """  #115 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        if TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #115 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        if not _coconut_match_check_3:  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #120 (line in Coconut source)
                k = _coconut_sentinel  #120 (line in Coconut source)
                x = _coconut_sentinel  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Leaf):  #120 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Leaf and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, Leaf, 'Leaf', 2)  #120 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_20[0]  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[1]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_3 = True  #120 (line in Coconut source)
            if _coconut_match_check_3:  #120 (line in Coconut source)
                k = _coconut_match_set_name_k  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)

                return [(k, x),]  #120 (line in Coconut source)

        if not _coconut_match_check_3:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_own = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #121 (line in Coconut source)
                prefix = _coconut_sentinel  #121 (line in Coconut source)
                own = _coconut_sentinel  #121 (line in Coconut source)
                children = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Branch):  #121 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Branch and _coconut.len(_coconut_match_temp_21) == 3 else _coconut_match_data_fields(_coconut_match_temp_21, Branch, 'Branch', 3)  #121 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_22[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_own = _coconut_match_temp_22[1]  #121 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_22[2]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_3 = True  #121 (line in Coconut source)
            if _coconut_match_check_3:  #121 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #121 (line in Coconut source)
                own = _coconut_match_set_name_own  #121 (line in Coconut source)
                children = _coconut_match_set_name_children  #121 (line in Coconut source)

                return ([(prefix, own.x),] if (isinstance)(own, Just) else []) + [  #122 (line in Coconut source)
                    (prefix.__mappend__(k), x) for k, x in toList(children)]  #123 (line in Coconut source)



        if _coconut_match_check_3 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toListT[A]:', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #127 (line in Coconut source)

def toList(trees: PrefixMap[_coconut_typevar_A_13]) -> T.List[(_coconut.typing.Tuple[Key, _coconut_typevar_A_13])]:  #127 (line in Coconut source)
    """
    toList :: PrefixMap a -> [(Key, a)]
    """  #130 (line in Coconut source)
    return [item for tree in trees.values() for item in toListT(tree)]  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #127 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def differenceWith(func: _coconut.typing.Callable[[_coconut_typevar_A_14, _coconut_typevar_B_0], Maybe[_coconut_typevar_A_14]], xs: PrefixMap[_coconut_typevar_A_14], ys: PrefixMap[_coconut_typevar_B_0]) -> PrefixMap[_coconut_typevar_A_14]:  #134 (line in Coconut source)
    """
    differenceWith :: (a -> b -> Maybe a) -> PrefixMap a -> PrefixMap b -> PrefixMap a
    -- what's in both is as func says, or nowhere if that's Nothing
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(  #139 (line in Coconut source)
        ((k, kept.x) for k, kept in ((k, (_maybe_with)(func, x, lookup(k, ys))) for k, x in toList(xs))  #140 (line in Coconut source)
        if (isinstance)(kept, Just)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWith)  #134 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    _coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #145 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def _maybe_with(func: _coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_B_1], Maybe[_coconut_typevar_A_15]], x: _coconut_typevar_A_15, y: Maybe[_coconut_typevar_B_1]) -> Maybe[_coconut_typevar_A_15]:  #145 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #145 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(func: _coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_B_1], Maybe[_coconut_typevar_A_15]], x: _coconut_typevar_A_15, y: Maybe[_coconut_typevar_B_1]) -> None:  #145 (line in Coconut source)
        if _coconut.isinstance(y, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #145 (line in Coconut source)
            pass  #145 (line in Coconut source)
        else:  #145 (line in Coconut source)
            _coconut.match_must_be_total(y)  #145 (line in Coconut source)

else:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    @_coconut_match_params('3 func, x, y')  #146 (line in Coconut source)
    def _maybe_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #145 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
        if not _coconut_match_check_4:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #147 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #147 (line in Coconut source)
                func = _coconut_sentinel  #147 (line in Coconut source)
                x = _coconut_sentinel  #147 (line in Coconut source)
                y = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs) and ("x" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #147 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #147 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Just):  #147 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #147 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_24[0]  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_4 = True  #147 (line in Coconut source)
            if _coconut_match_check_4:  #147 (line in Coconut source)
                func = _coconut_match_set_name_func  #147 (line in Coconut source)
                x = _coconut_match_set_name_x  #147 (line in Coconut source)
                y = _coconut_match_set_name_y  #147 (line in Coconut source)

                return _coconut_tail_call_of(func)(x, y)  #147 (line in Coconut source)

        if not _coconut_match_check_4:  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #148 (line in Coconut source)
                x = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #148 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Nothing):  #148 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #148 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_4 = True  #148 (line in Coconut source)
            if _coconut_match_check_4:  #148 (line in Coconut source)
                x = _coconut_match_set_name_x  #148 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #148 (line in Coconut source)



        if _coconut_match_check_4 is False:  #145 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe_with[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)




_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #151 (line in Coconut source)

def differenceWithT(  #151 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_16, _coconut_typevar_B_2], Maybe[_coconut_typevar_A_16]], xs: PrefixTree[_coconut_typevar_A_16], ys: PrefixTree[_coconut_typevar_B_2]  #152 (line in Coconut source)
    ) -> Maybe[PrefixTree[_coconut_typevar_A_16]]:  #153 (line in Coconut source)
    """
    differenceWithT :: (a -> b -> Maybe a) -> PrefixTree a -> PrefixTree b -> Maybe (PrefixTree a)
    """  #156 (line in Coconut source)
    _coconut_where_left_0 = differenceWith(func, _by_first(xs), _by_first(ys))  #158 (line in Coconut source)


    return next(map(Just, _coconut_where_left_0.values()), nothing)  #157 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWithT)  #151 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def _by_first(tree: PrefixTree[_coconut_typevar_A_17]) -> PrefixMap[_coconut_typevar_A_17]:  #161 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({_own(tree)[0].unKey[0]: tree})  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_first)  #161 (line in Coconut source)


__all__ = [  #164 (line in Coconut source)
    "PrefixTree",  #165 (line in Coconut source)
    "singleT",  #166 (line in Coconut source)
    "single",  #167 (line in Coconut source)
    "addPrefixT",  #168 (line in Coconut source)
    "insertT",  #169 (line in Coconut source)
    "insert",  #170 (line in Coconut source)
    "lookupT",  #171 (line in Coconut source)
    "lookup",  #172 (line in Coconut source)
    "fromList",  #173 (line in Coconut source)
    "toListT",  #174 (line in Coconut source)
    "toList",  #175 (line in Coconut source)
    "differenceWith",  #176 (line in Coconut source)
    "differenceWithT",  #177 (line in Coconut source)
    "PrefixMap",  #178 (line in Coconut source)
    "Leaf",  #179 (line in Coconut source)
    "Branch"]  #180 (line in Coconut source)
