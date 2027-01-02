#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9d712fbc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Toml/Type/PrefixTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Type.PrefixTree (the tomland package): maps from Keys, which keep what
their keys start with only once.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    PrefixMap = _coconut.TypeAliasType("PrefixMap", 'T.Mapping[Piece, PrefixTree[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    PrefixMap = _coconut_type_alias('PrefixMap', 'T.Mapping[Piece, PrefixTree[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #23 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_PrefixTree: 'PrefixTree[_coconut.typing.Any]'  #26 (line in Coconut source)
class _coconut_union_PrefixTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #26 (line in Coconut source)
    """
    data PrefixTree a = Leaf Key a | Branch Prefix (Maybe a) (PrefixMap a)
    -- a Branch has a value at a key, if there is one, and others whose keys
    --  start with it
    """  #31 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_PrefixTree[_coconut.typing.Any]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PrefixTree[_coconut.typing.Any]]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Branch')  #26 (line in Coconut source)

    def __mappend__(self: _coconut.typing.Union[Leaf[_coconut_typevar_A_1], Branch[_coconut_typevar_A_1]], other: PrefixTree[_coconut_typevar_B_0]) -> PrefixTree[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)
        return reduce(lambda tree, item: insertT(item[0], item[1], tree), toListT(other), self)  #37 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #26 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PrefixTree = _coconut.class_named(_coconut_py_str('PrefixTree'))(_coconut_union_PrefixTree)  #26 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.typing.Tuple['Key', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #32 (line in Coconut source)
        __match_args__ = ('key', 'value')  #32 (line in Coconut source)
        def __new__(cls, key: 'Key', value: '_coconut_typevar_A_1'):  #32 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def key(self) -> 'Key':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_1':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.NamedTuple("Leaf", [("key", 'Key'), ("value", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class Leaf(_coconut_union_PrefixTree[_coconut_typevar_A_1], _coconut_data_fields_Leaf[_coconut_typevar_A_1], _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('key', 'value')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        key: Key  #32 (line in Coconut source)
        value: _coconut_typevar_A_1  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #32 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut.typing.Tuple['Prefix', 'Maybe[_coconut_typevar_A_1]', 'T.Mapping[Piece, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #33 (line in Coconut source)
        __match_args__ = ('prefix', 'value', 'children')  #33 (line in Coconut source)
        def __new__(cls, prefix: 'Prefix', value: 'Maybe[_coconut_typevar_A_1]', children: 'T.Mapping[Piece, T.Any]'):  #33 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def prefix(self) -> 'Prefix':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def value(self) -> 'Maybe[_coconut_typevar_A_1]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def children(self) -> 'T.Mapping[Piece, T.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut.NamedTuple("Branch", [("prefix", 'Prefix'), ("value", 'Maybe[_coconut_typevar_A_1]'), ("children", 'T.Mapping[Piece, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class Branch(_coconut_union_PrefixTree[_coconut_typevar_A_1], _coconut_data_fields_Branch[_coconut_typevar_A_1], _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('prefix', 'value', 'children')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        prefix: Prefix  #33 (line in Coconut source)
        value: Maybe[_coconut_typevar_A_1]  #33 (line in Coconut source)
        children: T.Mapping[Piece, T.Any]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix, value, children,) = _coconut.data_field_getters(3)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix', 'value', 'children'))  #33 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    PrefixTree: _coconut.typing.TypeAlias = _coconut.typing.Union[Leaf[_coconut_typevar_A_1], Branch[_coconut_typevar_A_1]]  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_PrefixTree.__union_variants__ = (Leaf, Branch)  #26 (line in Coconut source)
    _coconut_union_PrefixTree.__union__ = _coconut_union_PrefixTree  #26 (line in Coconut source)
    PrefixTree = _coconut_union_PrefixTree  #26 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #40 (line in Coconut source)

def singleT(key: Key, x: _coconut_typevar_A_2) -> PrefixTree[_coconut_typevar_A_2]:  #40 (line in Coconut source)
    """
    singleT :: Key -> a -> PrefixTree a
    """  #43 (line in Coconut source)
    return Leaf(key, x)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleT)  #40 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def single(key: Key, x: _coconut_typevar_A_3) -> PrefixMap[_coconut_typevar_A_3]:  #47 (line in Coconut source)
    """
    single :: Key -> a -> PrefixMap a
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({key.unKey[0]: Leaf(key, x)})  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #47 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #54 (line in Coconut source)
    def addPrefixT(prefix: Prefix, tree: PrefixTree[_coconut_typevar_A_4]) -> PrefixTree[_coconut_typevar_A_4]:  #54 (line in Coconut source)
        """
    addPrefixT :: Prefix -> PrefixTree a -> PrefixTree a
    """  #54 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #54 (line in Coconut source)
            if _coconut.isinstance(tree, Leaf) or _coconut.isinstance(tree, Branch):  #54 (line in Coconut source)
                pass  #54 (line in Coconut source)
            else:  #54 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #54 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #59 (line in Coconut source)
            _coconut_case_k_0 = tree.key  #59 (line in Coconut source)
            _coconut_case_x_0 = tree.value  #59 (line in Coconut source)
            return Leaf(prefix.__mappend__(_coconut_case_k_0), _coconut_case_x_0)  #59 (line in Coconut source)
        if _coconut.isinstance(tree, Branch):  #60 (line in Coconut source)
            _coconut_case_k_1 = tree.prefix  #60 (line in Coconut source)
            _coconut_case_x_1 = tree.value  #60 (line in Coconut source)
            children = tree.children  #60 (line in Coconut source)
            return Branch(prefix.__mappend__(_coconut_case_k_1), _coconut_case_x_1, children)  #60 (line in Coconut source)


        raise _coconut.NotImplementedError  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    @_coconut_match_params('2 prefix, tree', {"prefix": 'Prefix'})  #54 (line in Coconut source)
    def addPrefixT(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """
    addPrefixT :: Prefix -> PrefixTree a -> PrefixTree a
    """  #54 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefix" not in _coconut_match_kwargs):  #59 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[0]  #59 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Leaf):  #59 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Leaf and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Leaf, 'Leaf', 2)  #59 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_1[0]  #59 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[1]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #59 (line in Coconut source)
                k = _coconut_match_set_name_k  #59 (line in Coconut source)
                x = _coconut_match_set_name_x  #59 (line in Coconut source)

                return Leaf(prefix.__mappend__(k), x)  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefix" not in _coconut_match_kwargs):  #60 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[0]  #60 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Branch):  #60 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Branch and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, Branch, 'Branch', 3)  #60 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_3[0]  #60 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[1]  #60 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_3[2]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #60 (line in Coconut source)
                k = _coconut_match_set_name_k  #60 (line in Coconut source)
                x = _coconut_match_set_name_x  #60 (line in Coconut source)
                children = _coconut_match_set_name_children  #60 (line in Coconut source)

                return Branch(prefix.__mappend__(k), x, children)  #60 (line in Coconut source)



        if _coconut_match_check_0 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addPrefixT[A]', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




if TYPE_CHECKING:  #63 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #63 (line in Coconut source)
    def _with_prefix(k: Key, tree: PrefixTree[_coconut_typevar_A_5]) -> PrefixTree[_coconut_typevar_A_5]:  #63 (line in Coconut source)
        """tree, whose key is known to be this instead."""  #63 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #63 (line in Coconut source)
            if _coconut.isinstance(tree, Leaf) or _coconut.isinstance(tree, Branch):  #63 (line in Coconut source)
                pass  #63 (line in Coconut source)
            else:  #63 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #63 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #66 (line in Coconut source)
            _coconut_case_x_2 = tree.value  #66 (line in Coconut source)
            return Leaf(k, _coconut_case_x_2)  #66 (line in Coconut source)
        if _coconut.isinstance(tree, Branch):  #67 (line in Coconut source)
            _coconut_case_x_3 = tree.value  #67 (line in Coconut source)
            children = tree.children  #67 (line in Coconut source)
            return Branch(k, _coconut_case_x_3, children)  #67 (line in Coconut source)


        raise _coconut.NotImplementedError  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    @_coconut_match_params('2 k, tree', {"k": 'Key'})  #63 (line in Coconut source)
    def _with_prefix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """tree, whose key is known to be this instead."""  #63 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        if not _coconut_match_check_1:  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("k" not in _coconut_match_kwargs):  #66 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #66 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Leaf):  #66 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Leaf and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Leaf, 'Leaf', 2)  #66 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                k = _coconut_match_set_name_k  #66 (line in Coconut source)
                x = _coconut_match_set_name_x  #66 (line in Coconut source)

                return Leaf(k, x)  #66 (line in Coconut source)

        if not _coconut_match_check_1:  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("k" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #67 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Branch):  #67 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Branch and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, Branch, 'Branch', 3)  #67 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[1]  #67 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_7[2]  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                k = _coconut_match_set_name_k  #67 (line in Coconut source)
                x = _coconut_match_set_name_x  #67 (line in Coconut source)
                children = _coconut_match_set_name_children  #67 (line in Coconut source)

                return Branch(k, x, children)  #67 (line in Coconut source)



        if _coconut_match_check_1 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_prefix[A]', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




if TYPE_CHECKING:  #70 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #70 (line in Coconut source)
    def _own(tree: PrefixTree[_coconut_typevar_A_6]) -> (_coconut.typing.Tuple[Key, Maybe[_coconut_typevar_A_6]]):  #70 (line in Coconut source)
        """The key of a tree, and its value there."""  #70 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #70 (line in Coconut source)
            if _coconut.isinstance(tree, Leaf) or _coconut.isinstance(tree, Branch):  #70 (line in Coconut source)
                pass  #70 (line in Coconut source)
            else:  #70 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #70 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #73 (line in Coconut source)
            _coconut_case_k_2 = tree.key  #73 (line in Coconut source)
            _coconut_case_x_4 = tree.value  #73 (line in Coconut source)
            return (_coconut_case_k_2, Just(_coconut_case_x_4))  #73 (line in Coconut source)
        if _coconut.isinstance(tree, Branch):  #74 (line in Coconut source)
            _coconut_case_k_3 = tree.prefix  #74 (line in Coconut source)
            _coconut_case_x_5 = tree.value  #74 (line in Coconut source)
            return (_coconut_case_k_3, _coconut_case_x_5)  #74 (line in Coconut source)


        raise _coconut.NotImplementedError  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_match_params('1 tree')  #70 (line in Coconut source)
    def _own(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """The key of a tree, and its value there."""  #70 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_2:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Leaf):  #73 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Leaf and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Leaf, 'Leaf', 2)  #73 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #73 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_9[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[1]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_2 = True  #73 (line in Coconut source)
            if _coconut_match_check_2:  #73 (line in Coconut source)
                k = _coconut_match_set_name_k  #73 (line in Coconut source)
                x = _coconut_match_set_name_x  #73 (line in Coconut source)

                return (k, Just(x))  #73 (line in Coconut source)

        if not _coconut_match_check_2:  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Branch):  #74 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Branch and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, Branch, 'Branch', 3)  #74 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_11[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[1]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_2 = True  #74 (line in Coconut source)
            if _coconut_match_check_2:  #74 (line in Coconut source)
                k = _coconut_match_set_name_k  #74 (line in Coconut source)
                x = _coconut_match_set_name_x  #74 (line in Coconut source)

                return (k, x)  #74 (line in Coconut source)



        if _coconut_match_check_2 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _own[A]', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def insertT(key: Key, x: _coconut_typevar_A_7, tree: PrefixTree[_coconut_typevar_A_7]) -> PrefixTree[_coconut_typevar_A_7]:  #77 (line in Coconut source)
    """
    insertT :: Key -> a -> PrefixTree a -> PrefixTree a
    """  #80 (line in Coconut source)
    own, _ = _own(tree)  #81 (line in Coconut source)
    children = tree.children if (_coconut.isinstance)(tree, Branch) else frozendict()  #82 (line in Coconut source)
    _coconut_case_match_to_0 = keysDiff(own, key)  #83 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #84 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Equal if TYPE_CHECKING or _coconut_type(Equal) is _coconut_type else _coconut_checkable(Equal)):  #84 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Equal, 'Equal', 0)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #84 (line in Coconut source)
            _coconut_case_match_check_0 = True  #84 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
        return (Leaf(key, x) if (_coconut.isinstance)(tree, Leaf) else Branch(key, Just(x), children))  #85 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #87 (line in Coconut source)
        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #87 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, NoPrefix if TYPE_CHECKING or _coconut_type(NoPrefix) is _coconut_type else _coconut_checkable(NoPrefix)):  #87 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, NoPrefix, 'NoPrefix', 0)  # type: _coconut_matched_fields  #87 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #87 (line in Coconut source)
                _coconut_case_match_check_0 = True  #87 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #87 (line in Coconut source)
            return _coconut_tail_call_of(error)("insertT: the keys must start with the same piece")  #87 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #88 (line in Coconut source)
        if TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #88 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #88 (line in Coconut source)
            rest = _coconut.unmatched  #88 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FstIsPref if TYPE_CHECKING or _coconut_type(FstIsPref) is _coconut_type else _coconut_checkable(FstIsPref)):  #88 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, FstIsPref, 'FstIsPref', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #88 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_14[0]  #88 (line in Coconut source)
                _coconut_case_match_check_0 = True  #88 (line in Coconut source)
        if _coconut_case_match_check_0:  #88 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #88 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #88 (line in Coconut source)
            return Branch(own, _own(tree)[1], insert(rest, x, children))  #88 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #89 (line in Coconut source)
        if TYPE_CHECKING:  #89 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #89 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #89 (line in Coconut source)
            rest = _coconut.unmatched  #89 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SndIsPref if TYPE_CHECKING or _coconut_type(SndIsPref) is _coconut_type else _coconut_checkable(SndIsPref)):  #89 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_0, SndIsPref, 'SndIsPref', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #89 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_15[0]  #89 (line in Coconut source)
                _coconut_case_match_check_0 = True  #89 (line in Coconut source)
        if _coconut_case_match_check_0:  #89 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #89 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #89 (line in Coconut source)
            return Branch(  #89 (line in Coconut source)
                key, Just(x), frozendict({rest.unKey[0]: _with_prefix(rest, tree)}))  #90 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #92 (line in Coconut source)
            _coconut_match_set_name_prefix = _coconut.unmatched  #92 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #92 (line in Coconut source)
            _coconut_match_set_name_new = _coconut.unmatched  #92 (line in Coconut source)
            prefix = _coconut.unmatched  #92 (line in Coconut source)
            rest = _coconut.unmatched  #92 (line in Coconut source)
            new = _coconut.unmatched  #92 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Diff if TYPE_CHECKING or _coconut_type(Diff) is _coconut_type else _coconut_checkable(Diff)):  #92 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Diff, 'Diff', 3)  # type: _coconut_matched_fields  #92 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #92 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_temp_16[0]  #92 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #92 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_16[2]  #92 (line in Coconut source)
                _coconut_case_match_check_0 = True  #92 (line in Coconut source)
        if _coconut_case_match_check_0:  #92 (line in Coconut source)
            prefix = _coconut_match_set_name_prefix  #92 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #92 (line in Coconut source)
            new = _coconut_match_set_name_new  #92 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #92 (line in Coconut source)
            return Branch(  #92 (line in Coconut source)
                prefix,  #93 (line in Coconut source)
                nothing,  #94 (line in Coconut source)
                frozendict(  #95 (line in Coconut source)
                    {rest.unKey[0]: _with_prefix(rest, tree), new.unKey[0]: Leaf(new, x)}))  #96 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Equal, 0)[0] or Equal) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(NoPrefix, 0)[0] or NoPrefix) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(FstIsPref, 1)[0] or FstIsPref) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(SndIsPref, 1)[0] or SndIsPref) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Diff, 3)[0] or Diff):  #83 (line in Coconut source)
                _coconut.match_already_handled()  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #83 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #83 (line in Coconut source)

    raise _coconut_MatchError('return match keysDiff(own, key):', _coconut_case_match_to_0)  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertT)  #77 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def insert(key: Key, x: _coconut_typevar_A_8, trees: PrefixMap[_coconut_typevar_A_8]) -> PrefixMap[_coconut_typevar_A_8]:  #101 (line in Coconut source)
    """
    insert :: Key -> a -> PrefixMap a -> PrefixMap a
    """  #104 (line in Coconut source)
    _coconut_where_first_0 = key.unKey[0]  #111 (line in Coconut source)


    return _coconut_tail_call_of(frozendict)({  #105 (line in Coconut source)
            **trees,  #107 (line in Coconut source)
            _coconut_where_first_0: insertT(key, x, trees[_coconut_where_first_0]) if _coconut_where_first_0 in trees else Leaf(key, x)})  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #101 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def lookupT(key: Key, tree: PrefixTree[_coconut_typevar_A_9]) -> Maybe[_coconut_typevar_A_9]:  #114 (line in Coconut source)
    """
    lookupT :: Key -> PrefixTree a -> Maybe a
    """  #117 (line in Coconut source)
    _coconut_case_match_to_1 = keysDiff(_own(tree)[0], key)  #118 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #119 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #119 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Equal if TYPE_CHECKING or _coconut_type(Equal) is _coconut_type else _coconut_checkable(Equal)):  #119 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_1, Equal, 'Equal', 0)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #119 (line in Coconut source)
            _coconut_case_match_check_1 = True  #119 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #119 (line in Coconut source)
        return _own(tree)[1]  #119 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #120 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #120 (line in Coconut source)
            rest = _coconut.unmatched  #120 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, FstIsPref if TYPE_CHECKING or _coconut_type(FstIsPref) is _coconut_type else _coconut_checkable(FstIsPref)):  #120 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_1, FstIsPref, 'FstIsPref', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #120 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_18[0]  #120 (line in Coconut source)
                _coconut_case_match_check_1 = True  #120 (line in Coconut source)
        if _coconut_case_match_check_1:  #120 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #120 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #120 (line in Coconut source)
            if (_coconut.isinstance)(tree, Branch):  #121 (line in Coconut source)
                return _coconut_tail_call_of(lookup)(rest, tree.children)  #121 (line in Coconut source)
            return nothing  #121 (line in Coconut source)
    return nothing  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupT)  #114 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def lookup(key: Key, trees: PrefixMap[_coconut_typevar_A_10]) -> Maybe[_coconut_typevar_A_10]:  #126 (line in Coconut source)
    """
    lookup :: Key -> PrefixMap a -> Maybe a
    """  #129 (line in Coconut source)
    if key.unKey[0] in trees:  #130 (line in Coconut source)
        return _coconut_tail_call_of(lookupT)(key, trees[key.unKey[0]])  #130 (line in Coconut source)
    return nothing  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #126 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #133 (line in Coconut source)

def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[Key, _coconut_typevar_A_11])]) -> PrefixMap[_coconut_typevar_A_11]:  #133 (line in Coconut source)
    """
    fromList :: [(Key, a)] -> PrefixMap a
    """  #136 (line in Coconut source)
    return reduce(lambda trees, item: insert(item[0], item[1], trees), items, frozendict())  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #133 (line in Coconut source)


if TYPE_CHECKING:  #140 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #140 (line in Coconut source)
    def toListT(tree: PrefixTree[_coconut_typevar_A_12]) -> T.List[(_coconut.typing.Tuple[Key, _coconut_typevar_A_12])]:  #140 (line in Coconut source)
        """
    toListT :: PrefixTree a -> [(Key, a)]
    """  #140 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #140 (line in Coconut source)
            if _coconut.isinstance(tree, Leaf) or _coconut.isinstance(tree, Branch):  #140 (line in Coconut source)
                pass  #140 (line in Coconut source)
            else:  #140 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #140 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #145 (line in Coconut source)
            _coconut_case_k_4 = tree.key  #145 (line in Coconut source)
            _coconut_case_x_6 = tree.value  #145 (line in Coconut source)
            return [(_coconut_case_k_4, _coconut_case_x_6),]  #145 (line in Coconut source)
        if _coconut.isinstance(tree, Branch):  #146 (line in Coconut source)
            prefix = tree.prefix  #146 (line in Coconut source)
            own = tree.value  #146 (line in Coconut source)
            children = tree.children  #146 (line in Coconut source)
            return ([(prefix, own.x),] if (isinstance)(own, Just) else []) + [  #147 (line in Coconut source)
                (prefix.__mappend__(k), x) for k, x in toList(children)]  #148 (line in Coconut source)


        raise _coconut.NotImplementedError  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    @_coconut_match_params('1 tree')  #140 (line in Coconut source)
    def toListT(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)
        """
    toListT :: PrefixTree a -> [(Key, a)]
    """  #140 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #140 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
        if not _coconut_match_check_3:  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Leaf):  #145 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Leaf and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, Leaf, 'Leaf', 2)  #145 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_20[0]  #145 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[1]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_3 = True  #145 (line in Coconut source)
            if _coconut_match_check_3:  #145 (line in Coconut source)
                k = _coconut_match_set_name_k  #145 (line in Coconut source)
                x = _coconut_match_set_name_x  #145 (line in Coconut source)

                return [(k, x),]  #145 (line in Coconut source)

        if not _coconut_match_check_3:  #146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Branch):  #146 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Branch and _coconut.len(_coconut_match_temp_21) == 3 else _coconut_match_data_fields(_coconut_match_temp_21, Branch, 'Branch', 3)  #146 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #146 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_22[0]  #146 (line in Coconut source)
                        _coconut_match_set_name_own = _coconut_match_temp_22[1]  #146 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_22[2]  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_3 = True  #146 (line in Coconut source)
            if _coconut_match_check_3:  #146 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #146 (line in Coconut source)
                own = _coconut_match_set_name_own  #146 (line in Coconut source)
                children = _coconut_match_set_name_children  #146 (line in Coconut source)

                return ([(prefix, own.x),] if (isinstance)(own, Just) else []) + [  #147 (line in Coconut source)
                    (prefix.__mappend__(k), x) for k, x in toList(children)]  #148 (line in Coconut source)



        if _coconut_match_check_3 is False:  #140 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toListT[A]', _coconut_match_args, _coconut_match_kwargs)  #140 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #152 (line in Coconut source)

def toList(trees: PrefixMap[_coconut_typevar_A_13]) -> T.List[(_coconut.typing.Tuple[Key, _coconut_typevar_A_13])]:  #152 (line in Coconut source)
    """
    toList :: PrefixMap a -> [(Key, a)]
    """  #155 (line in Coconut source)
    return [item for tree in trees.values() for item in toListT(tree)]  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #152 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #159 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def differenceWith(  #159 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_14, _coconut_typevar_B_1], Maybe[_coconut_typevar_A_14]],  #160 (line in Coconut source)
    xs: PrefixMap[_coconut_typevar_A_14],  #161 (line in Coconut source)
    ys: PrefixMap[_coconut_typevar_B_1]  #162 (line in Coconut source)
    ) -> PrefixMap[_coconut_typevar_A_14]:  #163 (line in Coconut source)
    """
    differenceWith :: (a -> b -> Maybe a) -> PrefixMap a -> PrefixMap b -> PrefixMap a
    -- what's in both is as func says, or nowhere if that's Nothing
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(  #168 (line in Coconut source)
        ((k, kept.x) for k,  #169 (line in Coconut source)
        kept in ((k, (_maybe_with)(func, x, lookup(k, ys))) for k, x in toList(xs))  #170 (line in Coconut source)
        if (isinstance)(kept, Just)))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWith)  #159 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    _coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #175 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def _maybe_with(func: _coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_B_2], Maybe[_coconut_typevar_A_15]], x: _coconut_typevar_A_15, y: Maybe[_coconut_typevar_B_2]) -> Maybe[_coconut_typevar_A_15]:  #175 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #175 (line in Coconut source)
            if _coconut.isinstance(y, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #175 (line in Coconut source)
                pass  #175 (line in Coconut source)
            else:  #175 (line in Coconut source)
                _coconut.match_must_be_total(y)  #175 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        if _coconut.isinstance(y, Just):  #177 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(y))[0]  #177 (line in Coconut source)
            return func(x, _coconut_case_y_0)  #177 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #178 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_0):  #178 (line in Coconut source)
            return Just(x)  #178 (line in Coconut source)


        raise _coconut.NotImplementedError  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('3 func, x, y')  #175 (line in Coconut source)
    def _maybe_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        if not _coconut_match_check_4:  #177 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs) and ("x" not in _coconut_match_kwargs):  #177 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #177 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #177 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #177 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #177 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_24[0]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_4 = True  #177 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #177 (line in Coconut source)
                        _coconut_match_check_4 = None  #177 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, Just, 'Just', 1, ())  #177 (line in Coconut source)
            if _coconut_match_check_4:  #177 (line in Coconut source)
                func = _coconut_match_set_name_func  #177 (line in Coconut source)
                x = _coconut_match_set_name_x  #177 (line in Coconut source)
                y = _coconut_match_set_name_y  #177 (line in Coconut source)

                return _coconut_tail_call_of(func)(x, y)  #177 (line in Coconut source)

        if not _coconut_match_check_4:  #178 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #178 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #178 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_4 = True  #178 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #178 (line in Coconut source)
                        _coconut_match_check_4 = None  #178 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_25, Nothing, 'Nothing', 0, ())  #178 (line in Coconut source)
            if _coconut_match_check_4:  #178 (line in Coconut source)
                x = _coconut_match_set_name_x  #178 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #178 (line in Coconut source)



        if not _coconut_match_check_4:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe_with[A, B]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #175 (line in Coconut source)




_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #181 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #181 (line in Coconut source)

def differenceWithT(  #181 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_16, _coconut_typevar_B_3], Maybe[_coconut_typevar_A_16]],  #182 (line in Coconut source)
    xs: PrefixTree[_coconut_typevar_A_16],  #183 (line in Coconut source)
    ys: PrefixTree[_coconut_typevar_B_3]  #184 (line in Coconut source)
    ) -> Maybe[PrefixTree[_coconut_typevar_A_16]]:  #185 (line in Coconut source)
    """
    differenceWithT :: (a -> b -> Maybe a) -> PrefixTree a -> PrefixTree b -> Maybe (PrefixTree a)
    """  #188 (line in Coconut source)
    _coconut_where_left_0 = differenceWith(func, _by_first(xs), _by_first(ys))  #190 (line in Coconut source)


    return next(map(Just, _coconut_where_left_0.values()), nothing)  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWithT)  #181 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def _by_first(tree: PrefixTree[_coconut_typevar_A_17]) -> PrefixMap[_coconut_typevar_A_17]:  #193 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(  #193 (line in Coconut source)
        {_own(tree)[0].unKey[0]: tree})  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_first)  #193 (line in Coconut source)


__all__ = [  #198 (line in Coconut source)
    "PrefixTree",  #199 (line in Coconut source)
    "singleT",  #200 (line in Coconut source)
    "single",  #201 (line in Coconut source)
    "addPrefixT",  #202 (line in Coconut source)
    "insertT",  #203 (line in Coconut source)
    "insert",  #204 (line in Coconut source)
    "lookupT",  #205 (line in Coconut source)
    "lookup",  #206 (line in Coconut source)
    "fromList",  #207 (line in Coconut source)
    "toListT",  #208 (line in Coconut source)
    "toList",  #209 (line in Coconut source)
    "differenceWith",  #210 (line in Coconut source)
    "differenceWithT",  #211 (line in Coconut source)
    "PrefixMap",  #212 (line in Coconut source)
    "Leaf",  #213 (line in Coconut source)
    "Branch"]  #214 (line in Coconut source)
