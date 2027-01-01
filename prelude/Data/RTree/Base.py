#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbd6223e8

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/RTree/Base.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.RTree.Base: the trees of Data.RTree. All leaves are at the same depth, and
any other node has two to four children, with the box around them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import math as _math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.foldable import mapM  #10 (line in Coconut source)
from prelude.base.show import showParen  #11 (line in Coconut source)
from prelude.base.show import showPrec  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.RTree.MBB import _touches  #13 (line in Coconut source)
from prelude.Data.RTree.MBB import area  #13 (line in Coconut source)
from prelude.Data.RTree.MBB import containsMBB  #13 (line in Coconut source)
from prelude.Data.RTree.MBB import isValidMBB  #13 (line in Coconut source)
from prelude.Data.RTree.MBB import MBB  #13 (line in Coconut source)
from prelude.Data.RTree.MBB import unionMBB  #13 (line in Coconut source)
from prelude.Data.RTree.MBB import unionsMBB  #13 (line in Coconut source)

#: how many children a node has at least and at most
_FEWEST, _MOST = 2, 4  #24 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_type_first_RTree(_coconut.type_first['RTree']): pass  # pyright: ignore[reportMissingTypeArgument]  #27 (line in Coconut source)
class _coconut_union_RTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
    """
    data RTree a = Empty | Leaf MBB a | Node MBB [RTree a]
    -- Functor, Foldable, and Traversable over the values, and Semigroup and
    --  Monoid, which join the values that are at the same key. Trees are the
    --  same if they have the same keys and values.
    """  #33 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_RTree[_coconut.typing.Any]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RTree[_coconut.typing.Any]]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('Empty', 'Leaf', 'Node')  #27 (line in Coconut source)

    @_coconut_tco  #39 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0], Node[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> RTree[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(func, self)  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __toList__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0], Node[_coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
        return _coconut_tail_call_of(values)(self)  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __traverse__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0], Node[_coconut_typevar_A_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)
        found = toList(self)  #44 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #45 (line in Coconut source)
            lambda ys: fromList(((k, y) for (k, _), y in zip(found, ys))),  #46 (line in Coconut source)
            mapM(func, [x for _, x in found]))  #47 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0], Node[_coconut_typevar_A_0]], other: RTree[_coconut_typevar_B_1]) -> RTree[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_1]]:  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
        return _coconut_tail_call_of(unionWith)(mappend, T.cast(T.Any, self), other)  #51 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    def __mempty__() -> RTree[T.Any]:  #54 (line in Coconut source)
        return Empty()  #54 (line in Coconut source)


    def __eq__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0], Node[_coconut_typevar_A_0]], other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
        return ((isinstance)(other, _TREES)  #57 (line in Coconut source)
            and dict(toList(self)) == dict(toList(T.cast(T.Any, other))))  #58 (line in Coconut source)


    def __hash__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0], Node[_coconut_typevar_A_0]]) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
        return hash(frozenset(toList(self)))  #61 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __showsPrec__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0], Node[_coconut_typevar_A_0]], d: int) -> _coconut.typing.Callable[[str], str]:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, (_coconut_left_section(_coconut.operator.add, "fromList " + showPrec(11, toList(self)))))  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #27 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RTree = _coconut.class_named(_coconut_py_str('RTree'))(_coconut_union_RTree)  #27 (line in Coconut source)
class Empty(_coconut_union_RTree[_coconut_typevar_A_0], _coconut.collections.namedtuple("Empty", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_tuple_Leaf(_coconut.typing.Tuple['MBB', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        pass  #35 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut_type_first_RTree, _coconut_data_tuple_Leaf[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('box', 'value')  #35 (line in Coconut source)
        def __new__(cls, box: 'MBB', value: '_coconut_typevar_A_0'):  #35 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def box(self) -> 'MBB':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.NamedTuple("Leaf", [("box", 'MBB'), ("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class Leaf(_coconut_union_RTree[_coconut_typevar_A_0], _coconut_data_fields_Leaf[_coconut_typevar_A_0], _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('box', 'value')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        box: MBB  #35 (line in Coconut source)
        value: _coconut_typevar_A_0  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (box, value,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('box', 'value'))  #35 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_tuple_Node(_coconut.typing.Tuple['MBB', '_coconut.typing.Sequence[RTree[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        pass  #36 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut_type_first_RTree, _coconut_data_tuple_Node[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('box', 'children')  #36 (line in Coconut source)
        def __new__(cls, box: 'MBB', children: '_coconut.typing.Sequence[RTree[_coconut_typevar_A_0]]'):  #36 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def box(self) -> 'MBB':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def children(self) -> '_coconut.typing.Sequence[RTree[_coconut_typevar_A_0]]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.NamedTuple("Node", [("box", 'MBB'), ("children", '_coconut.typing.Sequence[RTree[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class Node(_coconut_union_RTree[_coconut_typevar_A_0], _coconut_data_fields_Node[_coconut_typevar_A_0], _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('box', 'children')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        box: MBB  #36 (line in Coconut source)
        children: _coconut.typing.Sequence[RTree[_coconut_typevar_A_0]]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (box, children,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('box', 'children'))  #36 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    _coconut_never_type_RTree: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Leaf[_coconut.typing.Any], _coconut_data_tuple_Node[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #27 (line in Coconut source)
    RTree: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_RTree, Empty[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0], Node[_coconut_typevar_A_0]]  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union_RTree.__union_variants__ = (Empty, Leaf, Node)  #27 (line in Coconut source)
    _coconut_union_RTree.__union__ = _coconut_union_RTree  #27 (line in Coconut source)
    RTree = _coconut_union_RTree  #27 (line in Coconut source)

_TREES = (Empty, Leaf, Node)  #67 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #70 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #70 (line in Coconut source)
    def _mapped(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2], t: RTree[_coconut_typevar_A_1]) -> RTree[_coconut_typevar_B_2]:  #70 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #70 (line in Coconut source)
            if _coconut.isinstance(t, Empty) or _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Node):  #70 (line in Coconut source)
                pass  #70 (line in Coconut source)
            else:  #70 (line in Coconut source)
                _coconut.match_must_be_total(t)  #70 (line in Coconut source)
        if _coconut.isinstance(t, Empty):  #72 (line in Coconut source)
            return Empty()  #72 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #73 (line in Coconut source)
            _coconut_case_box_0 = t.box  #73 (line in Coconut source)
            x = t.value  #73 (line in Coconut source)
            return Leaf(_coconut_case_box_0, func(x))  #73 (line in Coconut source)
        if _coconut.isinstance(t, Node):  #74 (line in Coconut source)
            _coconut_case_box_1 = t.box  #74 (line in Coconut source)
            ts = t.children  #74 (line in Coconut source)
            return Node(_coconut_case_box_1, [_mapped(func, t) for t in ts])  #74 (line in Coconut source)


        raise _coconut.NotImplementedError  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_match_params('2 func, t')  #70 (line in Coconut source)
    def _mapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 2:  #72 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Empty):  #72 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Empty and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Empty, 'Empty', 0)  #72 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)

                return Empty()  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #73 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #73 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Leaf):  #73 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Leaf and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Leaf, 'Leaf', 2)  #73 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #73 (line in Coconut source)
                        _coconut_match_set_name_box = _coconut_match_temp_3[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[1]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                func = _coconut_match_set_name_func  #73 (line in Coconut source)
                box = _coconut_match_set_name_box  #73 (line in Coconut source)
                x = _coconut_match_set_name_x  #73 (line in Coconut source)

                return Leaf(box, func(x))  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #74 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Node):  #74 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Node and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Node, 'Node', 2)  #74 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_box = _coconut_match_temp_5[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_ts = _coconut_match_temp_5[1]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                func = _coconut_match_set_name_func  #74 (line in Coconut source)
                box = _coconut_match_set_name_box  #74 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #74 (line in Coconut source)

                return Node(box, [_mapped(func, t) for t in ts])  #74 (line in Coconut source)



        if _coconut_match_check_0 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mapped[A, B]', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)




def _node(children: _coconut.typing.Sequence[RTree[T.Any]]) -> RTree[T.Any]:  #77 (line in Coconut source)
    return Node(unionsMBB((_box(t) for t in children)), children)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #77 (line in Coconut source)


def _box(t: RTree[T.Any]) -> MBB:  #81 (line in Coconut source)
    return T.cast(T.Any, t).box  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_box)  #81 (line in Coconut source)


def empty() -> RTree[T.Any]:  #84 (line in Coconut source)
    """
    empty :: RTree a
    """  #87 (line in Coconut source)
    return Empty()  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty)  #84 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #91 (line in Coconut source)

def singleton(box: MBB, x: _coconut_typevar_A_2) -> RTree[_coconut_typevar_A_2]:  #91 (line in Coconut source)
    """
    singleton :: MBB -> a -> RTree a
    """  #94 (line in Coconut source)
    return Leaf(box, x)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #91 (line in Coconut source)


def null(t: RTree[T.Any]) -> bool:  #98 (line in Coconut source)
    """
    null :: RTree a -> Bool
    """  #101 (line in Coconut source)
    return (_coconut.isinstance)(t, Empty)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #98 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    def length(t: RTree[T.Any]) -> int:  #105 (line in Coconut source)
        """
    length :: RTree a -> Int
    """  #105 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #105 (line in Coconut source)
            if _coconut.isinstance(t, Empty) or _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Node):  #105 (line in Coconut source)
                pass  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                _coconut.match_must_be_total(t)  #105 (line in Coconut source)
        if _coconut.isinstance(t, Empty):  #110 (line in Coconut source)
            return 0  #110 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #111 (line in Coconut source)
            return 1  #111 (line in Coconut source)
        if _coconut.isinstance(t, Node):  #112 (line in Coconut source)
            ts = t.children  #112 (line in Coconut source)
            return sum((length(t) for t in ts))  #112 (line in Coconut source)


        raise _coconut.NotImplementedError  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'RTree[T.Any]', "return": 'int'})  #105 (line in Coconut source)
    def length(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    length :: RTree a -> Int
    """  #105 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        if not _coconut_match_check_1:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Empty):  #110 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Empty and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Empty, 'Empty', 0)  #110 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)

                return 0  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Leaf):  #111 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Leaf and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Leaf, 'Leaf', 2)  #111 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_match_check_1:  #111 (line in Coconut source)

                return 1  #111 (line in Coconut source)

        if not _coconut_match_check_1:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Node):  #112 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Node and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Node, 'Node', 2)  #112 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_ts = _coconut_match_temp_11[1]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #112 (line in Coconut source)

                return sum((length(t) for t in ts))  #112 (line in Coconut source)



        if _coconut_match_check_1 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def length', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




if TYPE_CHECKING:  #115 (line in Coconut source)
    def depth(t: RTree[T.Any]) -> int:  #115 (line in Coconut source)
        """
    depth :: RTree a -> Int
    """  #115 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #115 (line in Coconut source)
            if _coconut.isinstance(t, Empty) or _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Node):  #115 (line in Coconut source)
                pass  #115 (line in Coconut source)
            else:  #115 (line in Coconut source)
                _coconut.match_must_be_total(t)  #115 (line in Coconut source)
        if _coconut.isinstance(t, Empty):  #120 (line in Coconut source)
            return 0  #120 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #121 (line in Coconut source)
            return 1  #121 (line in Coconut source)
        if _coconut.isinstance(t, Node):  #122 (line in Coconut source)
            ts = t.children  #122 (line in Coconut source)
            return 1 + depth(ts[0])  #122 (line in Coconut source)


        # Lists:


        raise _coconut.NotImplementedError  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'RTree[T.Any]', "return": 'int'})  #115 (line in Coconut source)
    def depth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
        """
    depth :: RTree a -> Int
    """  #115 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        if not _coconut_match_check_2:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Empty):  #120 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Empty and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Empty, 'Empty', 0)  #120 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_2 = True  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)

                return 0  #120 (line in Coconut source)

        if not _coconut_match_check_2:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Leaf):  #121 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Leaf and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, Leaf, 'Leaf', 2)  #121 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)

                return 1  #121 (line in Coconut source)

        if not _coconut_match_check_2:  #122 (line in Coconut source)
            if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Node):  #122 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Node and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, Node, 'Node', 2)  #122 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_ts = _coconut_match_temp_17[1]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #122 (line in Coconut source)

                return 1 + depth(ts[0])  #122 (line in Coconut source)






        if _coconut_match_check_2 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def depth', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #128 (line in Coconut source)

def _evenly(xs: _coconut.typing.Sequence[_coconut_typevar_A_3], parts: int) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_3]]:  #128 (line in Coconut source)
    """The elements in as many parts as that, whose lengths differ by one at most."""  #129 (line in Coconut source)
    return [xs[len(xs) * i // parts:len(xs) * (i + 1) // parts] for i in range(parts)]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_evenly)  #128 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _packed(ts: _coconut.typing.Sequence[RTree[T.Any]]) -> RTree[T.Any]:  #133 (line in Coconut source)
    """
    A tree of trees of the same depth: what's in the same vertical strip and
    at about the same height in it goes into one node (Leutenegger's
    sort-tile-recursive way).
    """  #138 (line in Coconut source)
    if len(ts) == 1:  #139 (line in Coconut source)
        return ts[0]  #140 (line in Coconut source)
    nodes = -(-len(ts) // _MOST)  #141 (line in Coconut source)
    strips = _evenly(  #142 (line in Coconut source)
        sorted(ts, key=lambda t: _box(t).ulx + _box(t).brx), _math.ceil(_math.sqrt(nodes)))  #143 (line in Coconut source)
    return _coconut_tail_call_of(_packed)([  #145 (line in Coconut source)
        _node(group)  #146 (line in Coconut source)
        for strip in strips  #147 (line in Coconut source)
        for group in _evenly(  #148 (line in Coconut source)
            sorted(strip, key=lambda t: _box(t).uly + _box(t).bry),  #149 (line in Coconut source)
            -(-len(strip) // _MOST))])  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_packed)  #133 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def fromList(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[MBB, _coconut_typevar_A_4])]) -> RTree[_coconut_typevar_A_4]:  #155 (line in Coconut source)
    """
    fromList :: [(MBB, a)] -> RTree a
    -- with the first value for a key that's there more than once. This is much
    --  faster than inserting each, and makes a tree that's faster to look in.
    """  #160 (line in Coconut source)
    _coconut_where_found_0 = dict(reversed(list(pairs)))  #162 (line in Coconut source)


    if _coconut_where_found_0:  #161 (line in Coconut source)
        return _coconut_tail_call_of(_packed)([Leaf(k, x) for k, x in _coconut_where_found_0.items()])  #161 (line in Coconut source)
    return Empty()  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #155 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #165 (line in Coconut source)
    def toList(t: RTree[_coconut_typevar_A_5]) -> T.List[(_coconut.typing.Tuple[MBB, _coconut_typevar_A_5])]:  #165 (line in Coconut source)
        """
    toList :: RTree a -> [(MBB, a)]
    """  #165 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #165 (line in Coconut source)
            if _coconut.isinstance(t, Empty) or _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Node):  #165 (line in Coconut source)
                pass  #165 (line in Coconut source)
            else:  #165 (line in Coconut source)
                _coconut.match_must_be_total(t)  #165 (line in Coconut source)
        if _coconut.isinstance(t, Empty):  #170 (line in Coconut source)
            return []  #170 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #171 (line in Coconut source)
            box = t.box  #171 (line in Coconut source)
            x = t.value  #171 (line in Coconut source)
            return [(box, x),]  #171 (line in Coconut source)
        if _coconut.isinstance(t, Node):  #172 (line in Coconut source)
            ts = t.children  #172 (line in Coconut source)
            return [pair for t in ts for pair in toList(t)]  #172 (line in Coconut source)


        raise _coconut.NotImplementedError  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    @_coconut_match_params('1 t')  #165 (line in Coconut source)
    def toList(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """
    toList :: RTree a -> [(MBB, a)]
    """  #165 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_3:  #170 (line in Coconut source)
            if _coconut_match_args_len == 1:  #170 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Empty):  #170 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Empty and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, Empty, 'Empty', 0)  #170 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_3 = True  #170 (line in Coconut source)
            if _coconut_match_check_3:  #170 (line in Coconut source)

                return []  #170 (line in Coconut source)

        if not _coconut_match_check_3:  #171 (line in Coconut source)
            if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Leaf):  #171 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Leaf and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, Leaf, 'Leaf', 2)  #171 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_box = _coconut_match_temp_21[0]  #171 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[1]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_3 = True  #171 (line in Coconut source)
            if _coconut_match_check_3:  #171 (line in Coconut source)
                box = _coconut_match_set_name_box  #171 (line in Coconut source)
                x = _coconut_match_set_name_x  #171 (line in Coconut source)

                return [(box, x),]  #171 (line in Coconut source)

        if not _coconut_match_check_3:  #172 (line in Coconut source)
            if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Node):  #172 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Node and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, Node, 'Node', 2)  #172 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_ts = _coconut_match_temp_23[1]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_3 = True  #172 (line in Coconut source)
            if _coconut_match_check_3:  #172 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #172 (line in Coconut source)

                return [pair for t in ts for pair in toList(t)]  #172 (line in Coconut source)



        if _coconut_match_check_3 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toList[A]', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




def keys(t: RTree[T.Any]) -> T.List[MBB]:  #175 (line in Coconut source)
    """
    keys :: RTree a -> [MBB]
    """  #178 (line in Coconut source)
    return [k for k, _ in toList(t)]  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #175 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #182 (line in Coconut source)

def values(t: RTree[_coconut_typevar_A_6]) -> T.List[_coconut_typevar_A_6]:  #182 (line in Coconut source)
    """
    values :: RTree a -> [a]
    """  #185 (line in Coconut source)
    return [x for _, x in toList(t)]  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(values)  #182 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #189 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def foldWithMBB(leaf: _coconut.typing.Callable[[MBB, _coconut_typevar_A_7], _coconut_typevar_B_3], node: _coconut.typing.Callable[[MBB, _coconut.typing.Sequence[_coconut_typevar_B_3]], _coconut_typevar_B_3], none: _coconut_typevar_B_3, t: RTree[_coconut_typevar_A_7]) -> _coconut_typevar_B_3:  #189 (line in Coconut source)
        """
    foldWithMBB :: (MBB -> a -> b) -> (MBB -> [b] -> b) -> b -> RTree a -> b
    """  #189 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #189 (line in Coconut source)
            if _coconut.isinstance(t, Empty) or _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Node):  #189 (line in Coconut source)
                pass  #189 (line in Coconut source)
            else:  #189 (line in Coconut source)
                _coconut.match_must_be_total(t)  #189 (line in Coconut source)
        if _coconut.isinstance(t, Empty):  #194 (line in Coconut source)
            return none  #194 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #195 (line in Coconut source)
            _coconut_case_box_2 = t.box  #195 (line in Coconut source)
            x = t.value  #195 (line in Coconut source)
            return leaf(_coconut_case_box_2, x)  #195 (line in Coconut source)
        if _coconut.isinstance(t, Node):  #197 (line in Coconut source)
            _coconut_case_box_3 = t.box  #197 (line in Coconut source)
            ts = t.children  #197 (line in Coconut source)
            return node(  #196 (line in Coconut source)
                _coconut_case_box_3, [foldWithMBB(leaf, node, none, t) for t in ts])  #197 (line in Coconut source)


        # Changing:


        raise _coconut.NotImplementedError  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    @_coconut_match_params('4 leaf, node, none, t')  #189 (line in Coconut source)
    def foldWithMBB(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
        """
    foldWithMBB :: (MBB -> a -> b) -> (MBB -> [b] -> b) -> b -> RTree a -> b
    """  #189 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #189 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
        if not _coconut_match_check_4:  #194 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("none" not in _coconut_match_kwargs):  #194 (line in Coconut source)
                _coconut_match_set_name_none = _coconut_match_args[2]  #194 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[3]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Empty):  #194 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Empty and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, Empty, 'Empty', 0)  #194 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_4 = True  #194 (line in Coconut source)
            if _coconut_match_check_4:  #194 (line in Coconut source)
                none = _coconut_match_set_name_none  #194 (line in Coconut source)

                return none  #194 (line in Coconut source)

        if not _coconut_match_check_4:  #195 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("leaf" not in _coconut_match_kwargs):  #195 (line in Coconut source)
                _coconut_match_set_name_leaf = _coconut_match_args[0]  #195 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Leaf):  #195 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Leaf and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, Leaf, 'Leaf', 2)  #195 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #195 (line in Coconut source)
                        _coconut_match_set_name_box = _coconut_match_temp_27[0]  #195 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[1]  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_4 = True  #195 (line in Coconut source)
            if _coconut_match_check_4:  #195 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #195 (line in Coconut source)
                box = _coconut_match_set_name_box  #195 (line in Coconut source)
                x = _coconut_match_set_name_x  #195 (line in Coconut source)

                return _coconut_tail_call_of(leaf)(box, x)  #195 (line in Coconut source)

        if not _coconut_match_check_4:  #196 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("leaf" not in _coconut_match_kwargs) and ("node" not in _coconut_match_kwargs) and ("none" not in _coconut_match_kwargs):  #196 (line in Coconut source)
                _coconut_match_set_name_leaf = _coconut_match_args[0]  #196 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_args[1]  #196 (line in Coconut source)
                _coconut_match_set_name_none = _coconut_match_args[2]  #196 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[3]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Node):  #196 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Node and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, Node, 'Node', 2)  #196 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #196 (line in Coconut source)
                        _coconut_match_set_name_box = _coconut_match_temp_29[0]  #196 (line in Coconut source)
                        _coconut_match_set_name_ts = _coconut_match_temp_29[1]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_4 = True  #196 (line in Coconut source)
            if _coconut_match_check_4:  #196 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #196 (line in Coconut source)
                node = _coconut_match_set_name_node  #196 (line in Coconut source)
                none = _coconut_match_set_name_none  #196 (line in Coconut source)
                box = _coconut_match_set_name_box  #196 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #196 (line in Coconut source)

                return _coconut_tail_call_of(node)(  #196 (line in Coconut source)
                    box, [foldWithMBB(leaf, node, none, t) for t in ts])  #197 (line in Coconut source)






        if _coconut_match_check_4 is False:  #189 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def foldWithMBB[A, B]', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)




def _growth(box: MBB, t: RTree[T.Any]) -> (_coconut.typing.Tuple[float, float]):  #204 (line in Coconut source)
    """How much larger a tree's box gets with another in it, and how large it is."""  #205 (line in Coconut source)
    return (area(unionMBB(_box(t), box)) - area(_box(t)), area(_box(t)))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_growth)  #204 (line in Coconut source)


def _seeds(ts: _coconut.typing.Sequence[RTree[T.Any]]) -> (_coconut.typing.Tuple[int, int]):  #209 (line in Coconut source)
    """The positions of the two that waste the most space if they're together."""  #210 (line in Coconut source)
    if TYPE_CHECKING:  #211 (line in Coconut source)
        _coconut_lambda_0 = (  #214 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #213 (line in Coconut source)
                area(unionMBB(_box(ts[i]), _box(ts[j])))  #214 (line in Coconut source)
                - area(_box(ts[i]))  #215 (line in Coconut source)
                - area(_box(ts[j])))) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #216 (line in Coconut source)
    else:  #211 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #211 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #211 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #211 (line in Coconut source)
                i = _coconut.unmatched  #211 (line in Coconut source)
                j = _coconut.unmatched  #211 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #211 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_args[0]  #211 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) == 2)):  #211 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_30[0]  #211 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_30[1]  #211 (line in Coconut source)
            if _coconut_match_kwargs:  #211 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)
            i = _coconut_match_set_name_i  #211 (line in Coconut source)
            j = _coconut_match_set_name_j  #211 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #211 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)
            return (area(unionMBB(_box(ts[i]), _box(ts[j])))  #214 (line in Coconut source)
                    - area(_box(ts[i]))  #215 (line in Coconut source)
                    - area(_box(ts[j])))  #216 (line in Coconut source)

    return max(  #211 (line in Coconut source)
        ((i, j) for j in range(len(ts)) for i in range(j)),  #212 (line in Coconut source)
        key=(((lambda _coconut_lambda_arg_0: ([((  #213 (line in Coconut source)
            area(unionMBB(_box(ts[i]), _box(ts[j])))  #214 (line in Coconut source)
            - area(_box(ts[i]))  #215 (line in Coconut source)
            - area(_box(ts[j])))) for  #216 (line in Coconut source)
        [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seeds)  #209 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _split(ts: _coconut.typing.Sequence[RTree[T.Any]]) -> _coconut.typing.Sequence[RTree[T.Any]]:  #221 (line in Coconut source)
    """Two nodes for children that are too many for one (Guttman's quadratic way)."""  #222 (line in Coconut source)
    i, j = _seeds(ts)  #223 (line in Coconut source)
    return _coconut_tail_call_of(_shared)([ts[i],], [ts[j],], [t for k, t in enumerate(ts) if k not in (i, j)])  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #221 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _shared(  #227 (line in Coconut source)
    left: _coconut.typing.Sequence[RTree[T.Any]],  #228 (line in Coconut source)
    right: _coconut.typing.Sequence[RTree[T.Any]],  #229 (line in Coconut source)
    rest: _coconut.typing.Sequence[RTree[T.Any]]) -> _coconut.typing.Sequence[RTree[T.Any]]:  #230 (line in Coconut source)
    """The nodes that two lists of children become with the rest, each of which goes where it fits better."""  #232 (line in Coconut source)
    if not rest:  #233 (line in Coconut source)
        return [_node(left), _node(right)]  #234 (line in Coconut source)
    if len(left) + len(rest) <= _FEWEST:  #235 (line in Coconut source)
        return [_node([*left, *rest]), _node(right)]  #236 (line in Coconut source)
    if len(right) + len(rest) <= _FEWEST:  #237 (line in Coconut source)
        return [_node(left), _node([*right, *rest])]  #238 (line in Coconut source)
    box1, box2 = unionsMBB(map(_box, left)), unionsMBB(map(_box, right))  #239 (line in Coconut source)
    growths = [(  #240 (line in Coconut source)
            area(unionMBB(box1, _box(t))) - area(box1),  #242 (line in Coconut source)
            area(unionMBB(box2, _box(t))) - area(box2))  #243 (line in Coconut source)
        for t in rest]  #245 (line in Coconut source)
    # (the one that it matters the most for comes first)
    i = max(range(len(rest)), key=lambda i: abs(growths[i][0] - growths[i][1]))  #248 (line in Coconut source)
    others = [*rest[:i], *rest[i + 1:]]  #249 (line in Coconut source)
    if (growths[i][0], len(left)) < (growths[i][1], len(right)):  #250 (line in Coconut source)
        return _coconut_tail_call_of(_shared)([*left, rest[i]], right, others)  #251 (line in Coconut source)
    return _coconut_tail_call_of(_shared)(left, [*right, rest[i]], others)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shared)  #227 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _added(new: RTree[T.Any], levels: int, t: RTree[T.Any]) -> _coconut.typing.Sequence[RTree[T.Any]]:  #255 (line in Coconut source)
    """What a node becomes, one or two nodes, with a tree in it that belongs that many levels below it."""  #256 (line in Coconut source)
    ts = T.cast(T.Any, t).children  #257 (line in Coconut source)
    if levels == 1:  #258 (line in Coconut source)
        return _coconut_tail_call_of(_node_or_two)([new, *ts])  #259 (line in Coconut source)
    i = min(range(len(ts)), key=lambda i: _growth(_box(new), ts[i]))  #260 (line in Coconut source)
    return _coconut_tail_call_of(_node_or_two)([*ts[:i], *_added(new, levels - 1, ts[i]), *ts[i + 1:]])  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_added)  #255 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def _node_or_two(ts: _coconut.typing.Sequence[RTree[T.Any]]) -> _coconut.typing.Sequence[RTree[T.Any]]:  #264 (line in Coconut source)
    """The nodes that children become, which are two if they're too many for one."""  #265 (line in Coconut source)
    if len(ts) <= _MOST:  #266 (line in Coconut source)
        return [_node(ts),]  #266 (line in Coconut source)
    return _coconut_tail_call_of(_split)(ts)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node_or_two)  #264 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #269 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def unionDistinct(left: RTree[_coconut_typevar_A_8], right: RTree[_coconut_typevar_B_4]) -> RTree[_coconut.Union[_coconut_typevar_A_8, _coconut_typevar_B_4]]:  #269 (line in Coconut source)
    """
    unionDistinct :: RTree a -> RTree a -> RTree a
    -- faster than union, for trees that have no key in common
    """  #273 (line in Coconut source)
    less, more = sorted([left, right], key=depth)  #274 (line in Coconut source)
    if null(less):  #275 (line in Coconut source)
        return more  #276 (line in Coconut source)
    levels = depth(more) - depth(less)  #277 (line in Coconut source)
    found = [less, more] if levels == 0 else _added(less, levels, more)  #278 (line in Coconut source)
    if len(found) == 1:  #279 (line in Coconut source)
        return found[0]  #279 (line in Coconut source)
    return _coconut_tail_call_of(_node)(found)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionDistinct)  #269 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    def _with_value(box: MBB, change: _coconut.typing.Callable[[T.Any], T.Any], t: RTree[T.Any]) -> _coconut.typing.Optional[RTree[T.Any]]:  #282 (line in Coconut source)
        """The tree with the value at a key changed, or None if the key isn't there."""  #282 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #282 (line in Coconut source)
            if _coconut.isinstance(t, Empty) or _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Node):  #282 (line in Coconut source)
                pass  #282 (line in Coconut source)
            else:  #282 (line in Coconut source)
                _coconut.match_must_be_total(t)  #282 (line in Coconut source)
        if _coconut.isinstance(t, Empty):  #285 (line in Coconut source)
            return None  #285 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #286 (line in Coconut source)
            there = t.box  #286 (line in Coconut source)
            x = t.value  #286 (line in Coconut source)
            return Leaf(box, change(x)) if there == box else None  #287 (line in Coconut source)
        if _coconut.isinstance(t, Node):  #288 (line in Coconut source)
            whole = t.box  #288 (line in Coconut source)
            ts = t.children  #288 (line in Coconut source)
            return next((  #288 (line in Coconut source)
                    Node(whole, [*ts[:i], changed, *ts[i + 1:]])  #290 (line in Coconut source)
                    for i, t in enumerate(ts) if containsMBB(_box(t), box)  #291 (line in Coconut source)
                    for changed in (_with_value(box, change, t),) if changed is not None),  #292 (line in Coconut source)
                None)  #294 (line in Coconut source)


        raise _coconut.NotImplementedError  #282 (line in Coconut source)
else:  #282 (line in Coconut source)
    @_coconut_match_params('3 box, change, t', {"box": 'MBB', "change": '_coconut.typing.Callable[[T.Any], T.Any]', "t": 'RTree[T.Any]', "return": '_coconut.typing.Optional[RTree[T.Any]]'})  #282 (line in Coconut source)
    def _with_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """The tree with the value at a key changed, or None if the key isn't there."""  #282 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        if not _coconut_match_check_5:  #285 (line in Coconut source)
            if _coconut_match_args_len == 3:  #285 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #285 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Empty):  #285 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Empty and _coconut.len(_coconut_match_temp_31) == 0 else _coconut_match_data_fields(_coconut_match_temp_31, Empty, 'Empty', 0)  #285 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_5 = True  #285 (line in Coconut source)
            if _coconut_match_check_5:  #285 (line in Coconut source)

                return None  #285 (line in Coconut source)

        if not _coconut_match_check_5:  #286 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("box" not in _coconut_match_kwargs) and ("change" not in _coconut_match_kwargs):  #286 (line in Coconut source)
                _coconut_match_set_name_box = _coconut_match_args[0]  #286 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_match_args[1]  #286 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Leaf):  #286 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Leaf and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, Leaf, 'Leaf', 2)  #286 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #286 (line in Coconut source)
                        _coconut_match_set_name_there = _coconut_match_temp_34[0]  #286 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[1]  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_5 = True  #286 (line in Coconut source)
            if _coconut_match_check_5:  #286 (line in Coconut source)
                box = _coconut_match_set_name_box  #286 (line in Coconut source)
                change = _coconut_match_set_name_change  #286 (line in Coconut source)
                there = _coconut_match_set_name_there  #286 (line in Coconut source)
                x = _coconut_match_set_name_x  #286 (line in Coconut source)

                return Leaf(box, change(x)) if there == box else None  #287 (line in Coconut source)

        if not _coconut_match_check_5:  #288 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("box" not in _coconut_match_kwargs) and ("change" not in _coconut_match_kwargs):  #288 (line in Coconut source)
                _coconut_match_set_name_box = _coconut_match_args[0]  #288 (line in Coconut source)
                _coconut_match_set_name_change = _coconut_match_args[1]  #288 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Node):  #288 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is Node and _coconut.len(_coconut_match_temp_35) == 2 else _coconut_match_data_fields(_coconut_match_temp_35, Node, 'Node', 2)  #288 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #288 (line in Coconut source)
                        _coconut_match_set_name_whole = _coconut_match_temp_36[0]  #288 (line in Coconut source)
                        _coconut_match_set_name_ts = _coconut_match_temp_36[1]  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_5 = True  #288 (line in Coconut source)
            if _coconut_match_check_5:  #288 (line in Coconut source)
                box = _coconut_match_set_name_box  #288 (line in Coconut source)
                change = _coconut_match_set_name_change  #288 (line in Coconut source)
                whole = _coconut_match_set_name_whole  #288 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #288 (line in Coconut source)

                return next((  #288 (line in Coconut source)
                        Node(whole, [*ts[:i], changed, *ts[i + 1:]])  #290 (line in Coconut source)
                        for i, t in enumerate(ts) if containsMBB(_box(t), box)  #291 (line in Coconut source)
                        for changed in (_with_value(box, change, t),) if changed is not None),  #292 (line in Coconut source)
                    None)  #294 (line in Coconut source)



        if _coconut_match_check_5 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_value', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def insertWith(f: _coconut.typing.Callable[[_coconut_typevar_B_5, _coconut_typevar_A_9], _coconut.typing.Union[_coconut_typevar_A_9, _coconut_typevar_B_5]], box: MBB, x: _coconut_typevar_B_5, t: RTree[_coconut_typevar_A_9]) -> RTree[_coconut.Union[_coconut_typevar_A_9, _coconut_typevar_B_5]]:  #298 (line in Coconut source)
    """
    insertWith :: (a -> a -> a) -> MBB -> a -> RTree a -> RTree a
    -- f gets the new value first, and then the one that's there already
    """  #302 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := _with_value(box, _coconut_partial(f, x), t)) is None:  #303 (line in Coconut source)
        return _coconut_tail_call_of(unionDistinct)(Leaf(box, x), t)  #303 (line in Coconut source)
    return __coconut_none_coalesce_0__  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWith)  #298 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #306 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def insert(box: MBB, x: _coconut_typevar_B_6, t: RTree[_coconut_typevar_A_10]) -> RTree[_coconut.Union[_coconut_typevar_A_10, _coconut_typevar_B_6]]:  #306 (line in Coconut source)
    """
    insert :: MBB -> a -> RTree a -> RTree a
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(insertWith)(lambda new, _: new, box, x, t)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #306 (line in Coconut source)


if TYPE_CHECKING:  #313 (line in Coconut source)
    def _without(box: MBB, t: RTree[T.Any]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Sequence[RTree[T.Any]], _coconut.typing.Sequence[RTree[T.Any]]])]:  #313 (line in Coconut source)
        """
    What's left of a tree, if it's still enough for a node, without what's at a
    key, and the trees that have to be put somewhere else; or None if the key
    isn't there.
    """  #313 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #313 (line in Coconut source)
            if _coconut.isinstance(t, Empty) or _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Node):  #313 (line in Coconut source)
                pass  #313 (line in Coconut source)
            else:  #313 (line in Coconut source)
                _coconut.match_must_be_total(t)  #313 (line in Coconut source)
        if _coconut.isinstance(t, Empty):  #320 (line in Coconut source)
            return None  #320 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #321 (line in Coconut source)
            there = t.box  #321 (line in Coconut source)
            return ([], []) if there == box else None  #321 (line in Coconut source)
        if _coconut.isinstance(t, Node):  #322 (line in Coconut source)
            ts = t.children  #322 (line in Coconut source)
            return next((  #322 (line in Coconut source)
                    ([_node(left),], orphans) if len(left) >= _FEWEST else ([], [*left, *orphans])  #324 (line in Coconut source)
                    for i, t in enumerate(ts) if containsMBB(_box(t), box)  #325 (line in Coconut source)
                    for found in (_without(box, t),) if found is not None  #326 (line in Coconut source)
                    for left, orphans in (([*ts[:i], *found[0], *ts[i + 1:]], found[1]),)),  #327 (line in Coconut source)
                None)  #329 (line in Coconut source)


        raise _coconut.NotImplementedError  #313 (line in Coconut source)
else:  #313 (line in Coconut source)
    @_coconut_match_params('2 box, t', {"box": 'MBB', "t": 'RTree[T.Any]', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Sequence[RTree[T.Any]], _coconut.typing.Sequence[RTree[T.Any]]])]'})  #313 (line in Coconut source)
    def _without(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)
        """
    What's left of a tree, if it's still enough for a node, without what's at a
    key, and the trees that have to be put somewhere else; or None if the key
    isn't there.
    """  #313 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        if not _coconut_match_check_6:  #320 (line in Coconut source)
            if _coconut_match_args_len == 2:  #320 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #320 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Empty):  #320 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Empty and _coconut.len(_coconut_match_temp_37) == 0 else _coconut_match_data_fields(_coconut_match_temp_37, Empty, 'Empty', 0)  #320 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #320 (line in Coconut source)
                        if not _coconut_match_kwargs:  #320 (line in Coconut source)
                            _coconut_match_check_6 = True  #320 (line in Coconut source)
            if _coconut_match_check_6:  #320 (line in Coconut source)

                return None  #320 (line in Coconut source)

        if not _coconut_match_check_6:  #321 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("box" not in _coconut_match_kwargs):  #321 (line in Coconut source)
                _coconut_match_set_name_box = _coconut_match_args[0]  #321 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Leaf):  #321 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is Leaf and _coconut.len(_coconut_match_temp_39) == 2 else _coconut_match_data_fields(_coconut_match_temp_39, Leaf, 'Leaf', 2)  #321 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #321 (line in Coconut source)
                        _coconut_match_set_name_there = _coconut_match_temp_40[0]  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_6 = True  #321 (line in Coconut source)
            if _coconut_match_check_6:  #321 (line in Coconut source)
                box = _coconut_match_set_name_box  #321 (line in Coconut source)
                there = _coconut_match_set_name_there  #321 (line in Coconut source)

                return ([], []) if there == box else None  #321 (line in Coconut source)

        if not _coconut_match_check_6:  #322 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("box" not in _coconut_match_kwargs):  #322 (line in Coconut source)
                _coconut_match_set_name_box = _coconut_match_args[0]  #322 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #322 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Node):  #322 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Node and _coconut.len(_coconut_match_temp_41) == 2 else _coconut_match_data_fields(_coconut_match_temp_41, Node, 'Node', 2)  #322 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #322 (line in Coconut source)
                        _coconut_match_set_name_ts = _coconut_match_temp_42[1]  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_6 = True  #322 (line in Coconut source)
            if _coconut_match_check_6:  #322 (line in Coconut source)
                box = _coconut_match_set_name_box  #322 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #322 (line in Coconut source)

                return next((  #322 (line in Coconut source)
                        ([_node(left),], orphans) if len(left) >= _FEWEST else ([], [*left, *orphans])  #324 (line in Coconut source)
                        for i, t in enumerate(ts) if containsMBB(_box(t), box)  #325 (line in Coconut source)
                        for found in (_without(box, t),) if found is not None  #326 (line in Coconut source)
                        for left, orphans in (([*ts[:i], *found[0], *ts[i + 1:]], found[1]),)),  #327 (line in Coconut source)
                    None)  #329 (line in Coconut source)



        if _coconut_match_check_6 is False:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #333 (line in Coconut source)

def delete(box: MBB, t: RTree[_coconut_typevar_A_11]) -> RTree[_coconut_typevar_A_11]:  #333 (line in Coconut source)
    """
    delete :: MBB -> RTree a -> RTree a
    """  #336 (line in Coconut source)
    _coconut_where_found_1 = _without(box, t)  #338 (line in Coconut source)


    return t if _coconut_where_found_1 is None else reduce(unionDistinct, [*_coconut_where_found_1[0], *_coconut_where_found_1[1]], Empty())  #337 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #333 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #341 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #341 (line in Coconut source)

@_coconut_tco  #344 (line in Coconut source)
def unionWith(f: _coconut.typing.Callable[[_coconut_typevar_A_12, _coconut_typevar_B_7], _coconut.typing.Union[_coconut_typevar_A_12, _coconut_typevar_B_7]], left: RTree[_coconut_typevar_A_12], right: RTree[_coconut_typevar_B_7]) -> RTree[_coconut.Union[_coconut_typevar_A_12, _coconut_typevar_B_7]]:  #341 (line in Coconut source)
    """
    unionWith :: (a -> a -> a) -> RTree a -> RTree a -> RTree a
    """  #344 (line in Coconut source)
    n, m = length(left), length(right)  #345 (line in Coconut source)
    joined: T.Any = f  #346 (line in Coconut source)
    if 8 * n < m:  #347 (line in Coconut source)
        if TYPE_CHECKING:  #348 (line in Coconut source)
            _coconut_lambda_1 = (lambda t, _coconut_lambda_arg_1: ([(insertWith(joined, k, x, t)) for [k, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #349 (line in Coconut source)
        else:  #348 (line in Coconut source)
            @_coconut_tco  #348 (line in Coconut source)
            @_coconut_match_params('2 t, _coconut_match_arg_1')  #348 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #348 (line in Coconut source)
                if TYPE_CHECKING:  #348 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut.unmatched  #348 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut.unmatched  #348 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #348 (line in Coconut source)
                    t = _coconut.unmatched  #349 (line in Coconut source)
                    k = _coconut.unmatched  #349 (line in Coconut source)
                    x = _coconut.unmatched  #349 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #348 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #348 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("t" not in _coconut_match_kwargs)):  #348 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (t, (k, x))', _coconut_match_args, _coconut_match_kwargs)  #348 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #348 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1]  #348 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_43, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_43) == 2)):  #348 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (t, (k, x))', _coconut_match_args, _coconut_match_kwargs)  #348 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_43[0]  #348 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_43[1]  #348 (line in Coconut source)
                if _coconut_match_kwargs:  #348 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (t, (k, x))', _coconut_match_args, _coconut_match_kwargs)  #348 (line in Coconut source)
                t = _coconut_match_set_name_t  #348 (line in Coconut source)
                k = _coconut_match_set_name_k  #348 (line in Coconut source)
                x = _coconut_match_set_name_x  #348 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #348 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (t, (k, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #348 (line in Coconut source)
                return _coconut_tail_call_of(insertWith)(joined, k, x, t)  #349 (line in Coconut source)

        return reduce(  #348 (line in Coconut source)
            (((lambda t, _coconut_lambda_arg_1: ([(insertWith(joined, k, x, t)) for [k, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #349 (line in Coconut source)
            toList(left),  #350 (line in Coconut source)
            T.cast(T.Any, right))  #351 (line in Coconut source)
    if 8 * m < n:  #353 (line in Coconut source)
        if TYPE_CHECKING:  #354 (line in Coconut source)
            _coconut_lambda_2 = (lambda t, _coconut_lambda_arg_1: ([(insertWith(lambda new, old: joined(old, new), k, y, t)) for [k, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #355 (line in Coconut source)
        else:  #354 (line in Coconut source)
            @_coconut_tco  #354 (line in Coconut source)
            @_coconut_match_params('2 t, _coconut_match_arg_1')  #354 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)
                if TYPE_CHECKING:  #354 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut.unmatched  #354 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut.unmatched  #354 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #354 (line in Coconut source)
                    t = _coconut.unmatched  #355 (line in Coconut source)
                    k = _coconut.unmatched  #355 (line in Coconut source)
                    y = _coconut.unmatched  #355 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)
                # (if neither is much smaller than the other, it's faster to begin again)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("t" not in _coconut_match_kwargs)):  #354 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (t, (k, y))', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #354 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #354 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_44, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_44) == 2)):  #354 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (t, (k, y))', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_44[0]  #354 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_44[1]  #354 (line in Coconut source)
                if _coconut_match_kwargs:  #354 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (t, (k, y))', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)
                t = _coconut_match_set_name_t  #354 (line in Coconut source)
                k = _coconut_match_set_name_k  #354 (line in Coconut source)
                y = _coconut_match_set_name_y  #354 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #354 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (t, (k, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #354 (line in Coconut source)
                return _coconut_tail_call_of(insertWith)(lambda new, old: joined(old, new), k, y, t)  #355 (line in Coconut source)

        return reduce(  #354 (line in Coconut source)
            (((lambda t, _coconut_lambda_arg_1: ([(insertWith(lambda new, old: joined(old, new), k, y, t)) for [k, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #355 (line in Coconut source)
            toList(right),  #356 (line in Coconut source)
            T.cast(T.Any, left))  #357 (line in Coconut source)

    xs: T.Dict[MBB, T.Any] = dict(toList(left))  #360 (line in Coconut source)
    ys: T.Dict[MBB, T.Any] = dict(toList(right))  #361 (line in Coconut source)
    return _coconut_tail_call_of(fromList)([  #362 (line in Coconut source)
        *((k, f(x, ys[k]) if k in ys else x) for k, x in xs.items()),  #363 (line in Coconut source)
        *((k, y) for k, y in ys.items() if k not in xs)])  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #341 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #368 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #368 (line in Coconut source)

@_coconut_tco  #372 (line in Coconut source)
def union(left: RTree[_coconut_typevar_A_13], right: RTree[_coconut_typevar_B_8]) -> RTree[_coconut.Union[_coconut_typevar_A_13, _coconut_typevar_B_8]]:  #368 (line in Coconut source)
    """
    union :: RTree a -> RTree a -> RTree a
    -- with the left one's value for a key that's in both
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(unionWith)(lambda x, _: x, left, right)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #368 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #376 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #376 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def mapMaybe(f: _coconut.typing.Callable[[_coconut_typevar_A_14], Maybe[_coconut_typevar_B_9]], t: RTree[_coconut_typevar_A_14]) -> RTree[_coconut_typevar_B_9]:  #376 (line in Coconut source)
    """
    mapMaybe :: (a -> Maybe b) -> RTree a -> RTree b
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(  #380 (line in Coconut source)
        ((k, y.x) for k, y in ((k, f(x)) for k, x in toList(t)) if (isinstance)(y, Just)))  #381 (line in Coconut source)


# Looking for keys:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #376 (line in Coconut source)


if TYPE_CHECKING:  #388 (line in Coconut source)
    _coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #388 (line in Coconut source)
    def _search(might: _coconut.typing.Callable[[MBB], bool], wanted: _coconut.typing.Callable[[MBB], bool], t: RTree[_coconut_typevar_A_15]) -> T.List[(_coconut.typing.Tuple[MBB, _coconut_typevar_A_15])]:  #388 (line in Coconut source)
        """
    The leaves that are wanted, by their boxes, in the nodes that could have
    some, by theirs.
    """  #388 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #388 (line in Coconut source)
            if _coconut.isinstance(t, Empty) or _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Node):  #388 (line in Coconut source)
                pass  #388 (line in Coconut source)
            else:  #388 (line in Coconut source)
                _coconut.match_must_be_total(t)  #388 (line in Coconut source)
        if _coconut.isinstance(t, Empty):  #394 (line in Coconut source)
            return []  #394 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #395 (line in Coconut source)
            _coconut_case_box_4 = t.box  #395 (line in Coconut source)
            x = t.value  #395 (line in Coconut source)
            return [(_coconut_case_box_4, x),] if wanted(_coconut_case_box_4) else []  #395 (line in Coconut source)
        if _coconut.isinstance(t, Node):  #397 (line in Coconut source)
            _coconut_case_box_5 = t.box  #397 (line in Coconut source)
            ts = t.children  #397 (line in Coconut source)
            return ([pair for t in ts for pair in _search(might, wanted, t)] if might(_coconut_case_box_5) else [])  #397 (line in Coconut source)


        raise _coconut.NotImplementedError  #388 (line in Coconut source)
else:  #388 (line in Coconut source)
    @_coconut_match_params('3 might, wanted, t', {"might": '_coconut.typing.Callable[[MBB], bool]', "wanted": '_coconut.typing.Callable[[MBB], bool]'})  #388 (line in Coconut source)
    def _search(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)
        """
    The leaves that are wanted, by their boxes, in the nodes that could have
    some, by theirs.
    """  #388 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #388 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
        if not _coconut_match_check_7:  #394 (line in Coconut source)
            if _coconut_match_args_len == 3:  #394 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Empty):  #394 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is Empty and _coconut.len(_coconut_match_temp_45) == 0 else _coconut_match_data_fields(_coconut_match_temp_45, Empty, 'Empty', 0)  #394 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_7 = True  #394 (line in Coconut source)
            if _coconut_match_check_7:  #394 (line in Coconut source)

                return []  #394 (line in Coconut source)

        if not _coconut_match_check_7:  #395 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("wanted" not in _coconut_match_kwargs):  #395 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[1]  #395 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #395 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Leaf):  #395 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Leaf and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, Leaf, 'Leaf', 2)  #395 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #395 (line in Coconut source)
                        _coconut_match_set_name_box = _coconut_match_temp_48[0]  #395 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_48[1]  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_7 = True  #395 (line in Coconut source)
            if _coconut_match_check_7:  #395 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #395 (line in Coconut source)
                box = _coconut_match_set_name_box  #395 (line in Coconut source)
                x = _coconut_match_set_name_x  #395 (line in Coconut source)

                return [(box, x),] if wanted(box) else []  #395 (line in Coconut source)

        if not _coconut_match_check_7:  #396 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("might" not in _coconut_match_kwargs) and ("wanted" not in _coconut_match_kwargs):  #396 (line in Coconut source)
                _coconut_match_set_name_might = _coconut_match_args[0]  #396 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[1]  #396 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #396 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Node):  #396 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Node and _coconut.len(_coconut_match_temp_49) == 2 else _coconut_match_data_fields(_coconut_match_temp_49, Node, 'Node', 2)  #396 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #396 (line in Coconut source)
                        _coconut_match_set_name_box = _coconut_match_temp_50[0]  #396 (line in Coconut source)
                        _coconut_match_set_name_ts = _coconut_match_temp_50[1]  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_7 = True  #396 (line in Coconut source)
            if _coconut_match_check_7:  #396 (line in Coconut source)
                might = _coconut_match_set_name_might  #396 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #396 (line in Coconut source)
                box = _coconut_match_set_name_box  #396 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #396 (line in Coconut source)

                return ([pair for t in ts for pair in _search(might, wanted, t)] if might(box) else [])  #397 (line in Coconut source)



        if _coconut_match_check_7 is False:  #388 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _search[A]', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)




_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #401 (line in Coconut source)

@_coconut_tco  #404 (line in Coconut source)
def lookup(box: MBB, t: RTree[_coconut_typevar_A_16]) -> Maybe[_coconut_typevar_A_16]:  #401 (line in Coconut source)
    """
    lookup :: MBB -> RTree a -> Maybe a
    """  #404 (line in Coconut source)
    _coconut_where_found_2 = _search((_coconut_complex_partial(containsMBB, {1: box}, 2, ())), (_coconut_complex_partial(_coconut.operator.eq, {1: box}, 2, ())), t)  #406 (line in Coconut source)


    if _coconut_where_found_2:  #405 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_found_2[0][1])  #405 (line in Coconut source)
    return nothing  #405 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #401 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #409 (line in Coconut source)

@_coconut_tco  #413 (line in Coconut source)
def intersectWithKey(box: MBB, t: RTree[_coconut_typevar_A_17]) -> T.List[(_coconut.typing.Tuple[MBB, _coconut_typevar_A_17])]:  #409 (line in Coconut source)
    """
    intersectWithKey :: MBB -> RTree a -> [(MBB, a)]
    -- what has anything in common with a box, also if they only touch
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(_search)(_coconut_partial(_touches, box), _coconut_partial(_touches, box), t)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectWithKey)  #409 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #417 (line in Coconut source)

def intersect(box: MBB, t: RTree[_coconut_typevar_A_18]) -> T.List[_coconut_typevar_A_18]:  #417 (line in Coconut source)
    """
    intersect :: MBB -> RTree a -> [a]
    """  #420 (line in Coconut source)
    return [x for _, x in intersectWithKey(box, t)]  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect)  #417 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def lookupRangeWithKey(box: MBB, t: RTree[_coconut_typevar_A_19]) -> T.List[(_coconut.typing.Tuple[MBB, _coconut_typevar_A_19])]:  #424 (line in Coconut source)
    """
    lookupRangeWithKey :: MBB -> RTree a -> [(MBB, a)]
    -- what's inside of a box
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(_search)(_coconut_partial(_touches, box), _coconut_partial(containsMBB, box), t)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupRangeWithKey)  #424 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #432 (line in Coconut source)

def lookupRange(box: MBB, t: RTree[_coconut_typevar_A_20]) -> T.List[_coconut_typevar_A_20]:  #432 (line in Coconut source)
    """
    lookupRange :: MBB -> RTree a -> [a]
    """  #435 (line in Coconut source)
    return [x for _, x in lookupRangeWithKey(box, t)]  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupRange)  #432 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #439 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def lookupContainsRangeWithKey(box: MBB, t: RTree[_coconut_typevar_A_21]) -> T.List[(_coconut.typing.Tuple[MBB, _coconut_typevar_A_21])]:  #439 (line in Coconut source)
    """
    lookupContainsRangeWithKey :: MBB -> RTree a -> [(MBB, a)]
    -- what a box is inside of
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(_search)((_coconut_complex_partial(containsMBB, {1: box}, 2, ())), (_coconut_complex_partial(containsMBB, {1: box}, 2, ())), t)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupContainsRangeWithKey)  #439 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #447 (line in Coconut source)

def lookupContainsRange(box: MBB, t: RTree[_coconut_typevar_A_22]) -> T.List[_coconut_typevar_A_22]:  #447 (line in Coconut source)
    """
    lookupContainsRange :: MBB -> RTree a -> [a]
    """  #450 (line in Coconut source)
    return [x for _, x in lookupContainsRangeWithKey(box, t)]  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupContainsRange)  #447 (line in Coconut source)


if TYPE_CHECKING:  #454 (line in Coconut source)
    @_coconut_tco  #454 (line in Coconut source)
    def isValid(t: RTree[T.Any]) -> bool:  #454 (line in Coconut source)
        """
    isValid :: RTree a -> Bool
    -- whether a tree is as all of these functions make them
    """  #454 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #454 (line in Coconut source)
            if _coconut.isinstance(t, Empty) or _coconut.isinstance(t, Leaf) or _coconut.isinstance(t, Node):  #454 (line in Coconut source)
                pass  #454 (line in Coconut source)
            else:  #454 (line in Coconut source)
                _coconut.match_must_be_total(t)  #454 (line in Coconut source)
        if _coconut.isinstance(t, Empty):  #460 (line in Coconut source)
            return True  #460 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #461 (line in Coconut source)
            _coconut_case_box_6 = t.box  #461 (line in Coconut source)
            return isValidMBB(_coconut_case_box_6)  #461 (line in Coconut source)
        if _coconut.isinstance(t, Node):  #462 (line in Coconut source)
            _coconut_case_box_7 = t.box  #463 (line in Coconut source)
            ts = t.children  #463 (line in Coconut source)
            return (_FEWEST <= len(ts) <= _MOST  #463 (line in Coconut source)
                and _coconut_case_box_7 == unionsMBB((_box(t) for t in ts))  #464 (line in Coconut source)
                and len({depth(t) for t in ts}) == 1  #465 (line in Coconut source)
                and all((isValid(t) for t in ts)))  #466 (line in Coconut source)


        raise _coconut.NotImplementedError  #454 (line in Coconut source)
else:  #454 (line in Coconut source)
    @_coconut_tco  #454 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'RTree[T.Any]', "return": 'bool'})  #454 (line in Coconut source)
    def isValid(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #454 (line in Coconut source)
        """
    isValid :: RTree a -> Bool
    -- whether a tree is as all of these functions make them
    """  #454 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #454 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #454 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #454 (line in Coconut source)
        if not _coconut_match_check_8:  #460 (line in Coconut source)
            if _coconut_match_args_len == 1:  #460 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #460 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Empty):  #460 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Empty and _coconut.len(_coconut_match_temp_51) == 0 else _coconut_match_data_fields(_coconut_match_temp_51, Empty, 'Empty', 0)  #460 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #460 (line in Coconut source)
                        if not _coconut_match_kwargs:  #460 (line in Coconut source)
                            _coconut_match_check_8 = True  #460 (line in Coconut source)
            if _coconut_match_check_8:  #460 (line in Coconut source)

                return True  #460 (line in Coconut source)

        if not _coconut_match_check_8:  #461 (line in Coconut source)
            if _coconut_match_args_len == 1:  #461 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #461 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Leaf):  #461 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Leaf and _coconut.len(_coconut_match_temp_53) == 2 else _coconut_match_data_fields(_coconut_match_temp_53, Leaf, 'Leaf', 2)  #461 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #461 (line in Coconut source)
                        _coconut_match_set_name_box = _coconut_match_temp_54[0]  #461 (line in Coconut source)
                        if not _coconut_match_kwargs:  #461 (line in Coconut source)
                            _coconut_match_check_8 = True  #461 (line in Coconut source)
            if _coconut_match_check_8:  #461 (line in Coconut source)
                box = _coconut_match_set_name_box  #461 (line in Coconut source)

                return _coconut_tail_call_of(isValidMBB)(box)  #461 (line in Coconut source)

        if not _coconut_match_check_8:  #462 (line in Coconut source)
            if _coconut_match_args_len == 1:  #462 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #462 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Node):  #462 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is Node and _coconut.len(_coconut_match_temp_55) == 2 else _coconut_match_data_fields(_coconut_match_temp_55, Node, 'Node', 2)  #462 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #462 (line in Coconut source)
                        _coconut_match_set_name_box = _coconut_match_temp_56[0]  #462 (line in Coconut source)
                        _coconut_match_set_name_ts = _coconut_match_temp_56[1]  #462 (line in Coconut source)
                        if not _coconut_match_kwargs:  #462 (line in Coconut source)
                            _coconut_match_check_8 = True  #462 (line in Coconut source)
            if _coconut_match_check_8:  #462 (line in Coconut source)
                box = _coconut_match_set_name_box  #462 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #462 (line in Coconut source)

                return (_FEWEST <= len(ts) <= _MOST  #463 (line in Coconut source)
                    and box == unionsMBB((_box(t) for t in ts))  #464 (line in Coconut source)
                    and len({depth(t) for t in ts}) == 1  #465 (line in Coconut source)
                    and all((isValid(t) for t in ts)))  #466 (line in Coconut source)



        if _coconut_match_check_8 is False:  #454 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isValid', _coconut_match_args, _coconut_match_kwargs)  #454 (line in Coconut source)




__all__ = [  #470 (line in Coconut source)
    "RTree",  #471 (line in Coconut source)
    "Empty",  #472 (line in Coconut source)
    "Leaf",  #473 (line in Coconut source)
    "Node",  #474 (line in Coconut source)
    "empty",  #475 (line in Coconut source)
    "singleton",  #476 (line in Coconut source)
    "insert",  #477 (line in Coconut source)
    "insertWith",  #478 (line in Coconut source)
    "delete",  #479 (line in Coconut source)
    "mapMaybe",  #480 (line in Coconut source)
    "union",  #481 (line in Coconut source)
    "unionWith",  #482 (line in Coconut source)
    "unionDistinct",  #483 (line in Coconut source)
    "lookup",  #484 (line in Coconut source)
    "intersectWithKey",  #485 (line in Coconut source)
    "intersect",  #486 (line in Coconut source)
    "lookupRange",  #487 (line in Coconut source)
    "lookupRangeWithKey",  #488 (line in Coconut source)
    "lookupContainsRange",  #489 (line in Coconut source)
    "lookupContainsRangeWithKey",  #490 (line in Coconut source)
    "length",  #491 (line in Coconut source)
    "null",  #492 (line in Coconut source)
    "keys",  #493 (line in Coconut source)
    "values",  #494 (line in Coconut source)
    "fromList",  #495 (line in Coconut source)
    "toList",  #496 (line in Coconut source)
    "foldWithMBB",  #497 (line in Coconut source)
    "isValid",  #498 (line in Coconut source)
    "depth"]  #499 (line in Coconut source)
