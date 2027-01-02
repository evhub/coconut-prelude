#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2af91aeb

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Data/OrdPSQ.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.OrdPSQ (the psqueues package): priority search queues, which are both a map
from keys and a queue ordered by priority.

    queue = fromList([("ada", 3, "x"), ("alan", 1, "y")])
    findMin(queue) == Just(("alan", 1, "y"))
    lookup("ada", queue) == Just((3, "x"))
    findMin(insert("ada", 0, "x", queue)) == Just(("ada", 0, "x"))   # changes its priority

Queues are immutable. Looking up, inserting, deleting, and finding the minimum
all take O(log n) time or less, which makes them a good fit for Dijkstra's
algorithm, caches, and timers.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import MYPY, _coconut_after_mypy
    if MYPY:
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.foldable import traverse  #18 (line in Coconut source)
from prelude.base.show import showParen  #19 (line in Coconut source)
from prelude.base.show import showString  #19 (line in Coconut source)
from prelude.base.show import showsPrec  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)

# A weight-balanced tree, ordered by key: (size, key, priority, value, left,
#  right, best), where best is the smallest (priority, key) in the tree.
if TYPE_CHECKING:  #24 (line in Coconut source)
    _Node = _coconut.TypeAliasType("_Node", '_coconut.typing.Optional[T.Tuple[T.Any, ...]]')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _Node = _coconut_type_alias('_Node', '_coconut.typing.Optional[T.Tuple[T.Any, ...]]', _coconut.globals())  #24 (line in Coconut source)



def _count(node: _Node) -> int:  #27 (line in Coconut source)
    return 0 if node is None else node[0]  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #27 (line in Coconut source)


def _node(k: T.Any, p: T.Any, v: T.Any, left: _Node, right: _Node) -> _Node:  #30 (line in Coconut source)
    return (_count(left) + _count(right) + 1, k, p, v, left, right,  #31 (line in Coconut source)
        min([(p, k), *(child[6] for child in (left, right) if child is not None)]))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #30 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def _balanced(k: T.Any, p: T.Any, v: T.Any, left: _Node, right: _Node) -> _Node:  #36 (line in Coconut source)
    """_node, for when an insertion or a deletion has changed one side's size by one."""  #37 (line in Coconut source)
    size_l, size_r = _count(left), _count(right)  #38 (line in Coconut source)
    if size_l + size_r <= 1 or (size_l <= 3 * size_r and size_r <= 3 * size_l):  #39 (line in Coconut source)
        return _coconut_tail_call_of(_node)(k, p, v, left, right)  #40 (line in Coconut source)
    if size_r > size_l:  #41 (line in Coconut source)
        _, k2, p2, v2, mid, far, _ = T.cast(T.Any, right)  #42 (line in Coconut source)
        if _count(mid) < 2 * _count(far):  #43 (line in Coconut source)
            return _coconut_tail_call_of(_node)(k2, p2, v2, _node(k, p, v, left, mid), far)  #44 (line in Coconut source)
        _, k3, p3, v3, a, b, _ = mid  #45 (line in Coconut source)
        return _coconut_tail_call_of(_node)(k3, p3, v3, _node(k, p, v, left, a), _node(k2, p2, v2, b, far))  #46 (line in Coconut source)
    _, l2, q2, w2, outer, inner, _ = T.cast(T.Any, left)  #47 (line in Coconut source)
    if _count(inner) < 2 * _count(outer):  #48 (line in Coconut source)
        return _coconut_tail_call_of(_node)(l2, q2, w2, outer, _node(k, p, v, inner, right))  #49 (line in Coconut source)
    _, l3, q3, w3, c, d, _ = inner  #50 (line in Coconut source)
    return _coconut_tail_call_of(_node)(l3, q3, w3, _node(l2, q2, w2, outer, c), _node(k, p, v, d, right))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_balanced)  #36 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _find(key: T.Any, node: _Node) -> _Node:  #54 (line in Coconut source)
    while True:  #54 (line in Coconut source)
        if node is None or key == node[1]:  #55 (line in Coconut source)
            return node  #56 (line in Coconut source)
        try:  #57 (line in Coconut source)
            _coconut_tre_check_0 = _find is _coconut_recursive_func_0  #57 (line in Coconut source)
        except _coconut.NameError:  #57 (line in Coconut source)
            _coconut_tre_check_0 = False  #57 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #57 (line in Coconut source)
            (key, node,) = (key, node[4] if key < node[1] else node[5],)  #57 (line in Coconut source)
            continue  #57 (line in Coconut source)
        else:  #57 (line in Coconut source)
            return _coconut_tail_call_of(_find)(key, node[4] if key < node[1] else node[5])  #57 (line in Coconut source)
        return None  #54 (line in Coconut source)


_coconut_recursive_func_0 = _find  #54 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #54 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _insert(key: T.Any, p: T.Any, v: T.Any, node: _Node) -> _Node:  #60 (line in Coconut source)
    if node is None:  #61 (line in Coconut source)
        return _coconut_tail_call_of(_node)(key, p, v, None, None)  #62 (line in Coconut source)
    _, k2, p2, v2, left, right, _ = node  #63 (line in Coconut source)
    if key == k2:  #64 (line in Coconut source)
        return _coconut_tail_call_of(_node)(key, p, v, left, right)  #65 (line in Coconut source)
    if key < k2:  #66 (line in Coconut source)
        return _coconut_tail_call_of(_balanced)(k2, p2, v2, _insert(key, p, v, left), right)  #67 (line in Coconut source)
    return _coconut_tail_call_of(_balanced)(k2, p2, v2, left, _insert(key, p, v, right))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert)  #60 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _delete(key: T.Any, node: _Node) -> _Node:  #71 (line in Coconut source)
    if node is None:  #72 (line in Coconut source)
        return None  #73 (line in Coconut source)
    _, k2, p2, v2, left, right, _ = node  #74 (line in Coconut source)
    if key == k2:  #75 (line in Coconut source)
        return _coconut_tail_call_of(_glued)(left, right)  #76 (line in Coconut source)
    if key < k2:  #77 (line in Coconut source)
        return _coconut_tail_call_of(_balanced)(k2, p2, v2, _delete(key, left), right)  #78 (line in Coconut source)
    return _coconut_tail_call_of(_balanced)(k2, p2, v2, left, _delete(key, right))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delete)  #71 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _glued(left: _Node, right: _Node) -> _Node:  #82 (line in Coconut source)
    """Two trees whose sizes are balanced, with every key in left before every key in right."""  #83 (line in Coconut source)
    if left is None or right is None:  #84 (line in Coconut source)
        return right if left is None else left  #85 (line in Coconut source)
    # (the key next to the other tree, from the larger one, goes in the middle)
    if _count(left) > _count(right):  #87 (line in Coconut source)
        _, k, p, v, _, _, _ = _outermost(5, left)  #88 (line in Coconut source)
        return _coconut_tail_call_of(_balanced)(k, p, v, _delete(k, left), right)  #89 (line in Coconut source)
    _, k2, p2, v2, _, _, _ = _outermost(4, right)  #90 (line in Coconut source)
    return _coconut_tail_call_of(_balanced)(k2, p2, v2, left, _delete(k2, right))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_glued)  #82 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _outermost(side: int, node: T.Any) -> T.Any:  #94 (line in Coconut source)
    while True:  #94 (line in Coconut source)
        if node[side] is None:  #95 (line in Coconut source)
            return node  #96 (line in Coconut source)
        try:  #97 (line in Coconut source)
            _coconut_tre_check_0 = _outermost is _coconut_recursive_func_1  #97 (line in Coconut source)
        except _coconut.NameError:  #97 (line in Coconut source)
            _coconut_tre_check_0 = False  #97 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #97 (line in Coconut source)
            (side, node,) = (side, node[side],)  #97 (line in Coconut source)
            continue  #97 (line in Coconut source)
        else:  #97 (line in Coconut source)
            return _coconut_tail_call_of(_outermost)(side, node[side])  #97 (line in Coconut source)
        return None  #94 (line in Coconut source)


_coconut_recursive_func_1 = _outermost  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outermost)  #94 (line in Coconut source)


def _items(node: _Node) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any, T.Any])]:  #100 (line in Coconut source)
    if node is not None:  #101 (line in Coconut source)
        yield from _items(node[4])  #102 (line in Coconut source)
        yield (node[1], node[2], node[3])  #103 (line in Coconut source)
        yield from _items(node[5])  #104 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #100 (line in Coconut source)


def _mapped(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], node: _Node) -> _Node:  #107 (line in Coconut source)
    if node is None:  #108 (line in Coconut source)
        return None  #109 (line in Coconut source)
    n, k, p, v, left, right, best = node  #110 (line in Coconut source)
    return (n, k, p, func(k, p, v), _mapped(func, left), _mapped(func, right), best)  #111 (line in Coconut source)


# (type checkers take what a data type iterates over from its fields' types)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #107 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #116 (line in Coconut source)
_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #116 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #116 (line in Coconut source)
if TYPE_CHECKING:  #116 (line in Coconut source)
    class _coconut_data_fields_OrdPSQ(_coconut.data_own.contains, _coconut.data_own.getitem, _coconut.typing.Tuple['(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_P_0, _coconut_typevar_V_0])', ...], _coconut.data_fields_of[_coconut.typing.Tuple['T.Any']], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_P_0, _coconut_typevar_V_0]):  #116 (line in Coconut source)
        __match_args__ = ('tree',)  #116 (line in Coconut source)
        def __new__(cls, tree: 'T.Any') -> 'OrdPSQ[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
        @_coconut.property  #116 (line in Coconut source)
        def tree(self) -> 'T.Any':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    class _coconut_data_fields_OrdPSQ(_coconut.NamedTuple("OrdPSQ", [("tree", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_P_0, _coconut_typevar_V_0]):  #116 (line in Coconut source)
        __slots__ = ()  #116 (line in Coconut source)
@derive_data_methods  #115 (line in Coconut source)
class OrdPSQ(_coconut_data_fields_OrdPSQ[_coconut_typevar_K_0, _coconut_typevar_P_0, _coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_P_0, _coconut_typevar_V_0]):  #116 (line in Coconut source)
    """
    data OrdPSQ k p v
    """  #119 (line in Coconut source)

    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('tree',)  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        tree: T.Any  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tree,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)

    def __iter__(self) -> T.Iterator[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_P_0, _coconut_typevar_V_0])]:  #121 (line in Coconut source)
        return iter(_items(self.tree))  #121 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def __len__(self) -> int:  #123 (line in Coconut source)
        return _coconut_tail_call_of(_count)(self.tree)  #123 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #125 (line in Coconut source)
        return list(self)[i]  #125 (line in Coconut source)


    def __bool__(self) -> bool:  #127 (line in Coconut source)
        return self.tree is not None  #127 (line in Coconut source)


    def __contains__(self, key: T.Any) -> bool:  #129 (line in Coconut source)
        return _find(key, self.tree) is not None  #129 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #131 (line in Coconut source)
        return ((isinstance)(other, OrdPSQ) and list(self) == list(other))  #132 (line in Coconut source)


    def __hash__(self) -> int:  #135 (line in Coconut source)
        return hash(tuple(self))  #135 (line in Coconut source)


    def __repr__(self) -> str:  #137 (line in Coconut source)
        return f"fromList({list(self)!r})"  #137 (line in Coconut source)


    @_coconut_tco  #139 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #139 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_base_compose(showsPrec(11, list(self)), (showString("fromList "), 0, False)))  #140 (line in Coconut source)


    @_coconut_tco  #142 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_V_0], T.Any]) -> OrdPSQ[_coconut_typevar_K_0, _coconut_typevar_P_0, T.Any]:  #142 (line in Coconut source)
        return _coconut_tail_call_of(map)(  #142 (line in Coconut source)
            lambda _, _p, v: func(v), self)  #143 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_V_0]:  #146 (line in Coconut source)
        return [v for _, _p, v in self]  #146 (line in Coconut source)


    @_coconut_tco  #148 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #148 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #149 (line in Coconut source)
            lambda vals: fromList(((k, p, v) for (k, p, _), v in zip(self, vals))),  #150 (line in Coconut source)
            traverse(func, list(self.__toList__())))  #149 (line in Coconut source)


    #: empty :: OrdPSQ k p v

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tree',))  #149 (line in Coconut source)

empty: OrdPSQ[T.Any, T.Any, T.Any] = OrdPSQ(None)  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)


def null(queue: OrdPSQ[T.Any, T.Any, T.Any]) -> bool:  #158 (line in Coconut source)
    """
    null :: OrdPSQ k p v -> Bool
    """  #161 (line in Coconut source)
    return queue.tree is None  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #158 (line in Coconut source)


def size(queue: OrdPSQ[T.Any, T.Any, T.Any]) -> int:  #165 (line in Coconut source)
    """
    size :: OrdPSQ k p v -> Int
    """  #168 (line in Coconut source)
    return len(queue)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #165 (line in Coconut source)


def member(key: T.Any, queue: OrdPSQ[T.Any, T.Any, T.Any]) -> bool:  #172 (line in Coconut source)
    """
    member :: Ord k => k -> OrdPSQ k p v -> Bool
    """  #175 (line in Coconut source)
    return key in queue  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #172 (line in Coconut source)


if TYPE_CHECKING:  #179 (line in Coconut source)
    _coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #179 (line in Coconut source)
    _coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    def lookup(key: T.Any, queue: OrdPSQ[T.Any, _coconut_typevar_P_1, _coconut_typevar_V_1]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_P_1, _coconut_typevar_V_1])]:  #179 (line in Coconut source)
        """
    lookup :: Ord k => k -> OrdPSQ k p v -> Maybe (p, v)
    -- the priority and the value of a key
    """  #179 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #179 (line in Coconut source)
            if _coconut.isinstance(queue, OrdPSQ):  #179 (line in Coconut source)
                pass  #179 (line in Coconut source)
            else:  #179 (line in Coconut source)
                _coconut.match_must_be_total(queue)  #179 (line in Coconut source)
        if _coconut.isinstance(queue, OrdPSQ):  #185 (line in Coconut source)
            root = queue.tree  #185 (line in Coconut source)
            _coconut_where_node_0 = _find(key, root)  #188 (line in Coconut source)


            return (nothing if _coconut_where_node_0 is None else Just((_coconut_where_node_0[2], _coconut_where_node_0[3])))  #186 (line in Coconut source)

        raise _coconut.NotImplementedError  #179 (line in Coconut source)
else:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    @_coconut_match_params('2 key, queue', {"key": 'T.Any'})  #179 (line in Coconut source)
    def lookup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)
        """
    lookup :: Ord k => k -> OrdPSQ k p v -> Maybe (p, v)
    -- the priority and the value of a key
    """  #179 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #179 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
        if not _coconut_match_check_0:  #185 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #185 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #185 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, OrdPSQ if TYPE_CHECKING or _coconut_type(OrdPSQ) is _coconut_type else _coconut_checkable(OrdPSQ)):  #185 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, OrdPSQ, 'OrdPSQ', 1)  #185 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_root = _coconut_match_temp_1[0]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_0 = True  #185 (line in Coconut source)
            if _coconut_match_check_0:  #185 (line in Coconut source)
                key = _coconut_match_set_name_key  #185 (line in Coconut source)
                root = _coconut_match_set_name_root  #185 (line in Coconut source)

                _coconut_where_node_0 = _find(key, root)  #188 (line in Coconut source)


                if _coconut_where_node_0 is None:  #186 (line in Coconut source)
                    return nothing  #186 (line in Coconut source)
                return _coconut_tail_call_of(Just)((_coconut_where_node_0[2], _coconut_where_node_0[3]))  #186 (line in Coconut source)


        if _coconut_match_check_0 is False:  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lookup[P, V]', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)




if TYPE_CHECKING:  #191 (line in Coconut source)
    _coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #191 (line in Coconut source)
    _coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #191 (line in Coconut source)
    _coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def findMin(queue: OrdPSQ[_coconut_typevar_K_1, _coconut_typevar_P_2, _coconut_typevar_V_2]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_K_1, _coconut_typevar_P_2, _coconut_typevar_V_2])]:  #191 (line in Coconut source)
        """
    findMin :: (Ord k, Ord p) => OrdPSQ k p v -> Maybe (k, p, v)
    -- the element with the smallest priority (and, of those, the smallest key)
    """  #191 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #191 (line in Coconut source)
            if _coconut.isinstance(queue, OrdPSQ):  #191 (line in Coconut source)
                pass  #191 (line in Coconut source)
            else:  #191 (line in Coconut source)
                _coconut.match_must_be_total(queue)  #191 (line in Coconut source)
        if _coconut.isinstance(queue, OrdPSQ) and queue.tree is None and _coconut.bool():  #197 (line in Coconut source)
            return nothing  #197 (line in Coconut source)
        if _coconut.isinstance(queue, OrdPSQ):  #198 (line in Coconut source)
            root = _coconut_sentinel  #198 (line in Coconut source)
            _coconut_where_node_1: T.Any = _find(root[6][1], root)  #199 (line in Coconut source)


            return Just(_coconut_where_node_1[1:4])  #198 (line in Coconut source)

        raise _coconut.NotImplementedError  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('1 queue')  #191 (line in Coconut source)
    def findMin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)
        """
    findMin :: (Ord k, Ord p) => OrdPSQ k p v -> Maybe (k, p, v)
    -- the element with the smallest priority (and, of those, the smallest key)
    """  #191 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        if not _coconut_match_check_1:  #197 (line in Coconut source)
            if not TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], OrdPSQ if TYPE_CHECKING or _coconut_type(OrdPSQ) is _coconut_type else _coconut_checkable(OrdPSQ))) if _coconut_match_args_len == 1 else False  #197 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #197 (line in Coconut source)
                if _coconut_match_args_len == 1:  #197 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #197 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, OrdPSQ if TYPE_CHECKING or _coconut_type(OrdPSQ) is _coconut_type else _coconut_checkable(OrdPSQ))):  #197 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, OrdPSQ, 'OrdPSQ', 1)  #197 (line in Coconut source)
                        if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] is None):  #197 (line in Coconut source)
                            if not _coconut_match_kwargs:  #197 (line in Coconut source)
                                _coconut_match_check_1 = True  #197 (line in Coconut source)
                if _coconut_match_check_1:  #197 (line in Coconut source)

                    return nothing  #197 (line in Coconut source)

        if not _coconut_match_check_1:  #198 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #198 (line in Coconut source)
                if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #198 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, OrdPSQ if TYPE_CHECKING or _coconut_type(OrdPSQ) is _coconut_type else _coconut_checkable(OrdPSQ))):  #198 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, OrdPSQ, 'OrdPSQ', 1)  #198 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #198 (line in Coconut source)
                            _coconut_match_set_name_root = _coconut_match_temp_5[0]  #198 (line in Coconut source)
                            if not _coconut_match_kwargs:  #198 (line in Coconut source)
                                _coconut_match_check_1 = True  #198 (line in Coconut source)
                if _coconut_match_check_1:  #198 (line in Coconut source)
                    root = _coconut_match_set_name_root  #198 (line in Coconut source)

                    _coconut_where_node_1: T.Any = _find(root[6][1], root)  #199 (line in Coconut source)


                    return _coconut_tail_call_of(Just)(_coconut_where_node_1[1:4])  #198 (line in Coconut source)


        if _coconut_match_check_1 is False:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def findMin[K, P, V]', _coconut_match_args, _coconut_match_kwargs)  #191 (line in Coconut source)




_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def singleton(key: _coconut_typevar_K_2, priority: _coconut_typevar_P_3, val: _coconut_typevar_V_3) -> OrdPSQ[_coconut_typevar_K_2, _coconut_typevar_P_3, _coconut_typevar_V_3]:  #202 (line in Coconut source)
    """
    singleton :: k -> p -> v -> OrdPSQ k p v
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(OrdPSQ)(_node(key, priority, val, None, None))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #202 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_K2_0 = _coconut.typing.TypeVar("_coconut_typevar_K2_0", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_P2_0 = _coconut.typing.TypeVar("_coconut_typevar_P2_0", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_V2_0 = _coconut.typing.TypeVar("_coconut_typevar_V2_0", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #218 (line in Coconut source)
def insert(  #209 (line in Coconut source)
    key: _coconut_typevar_K_3,  #210 (line in Coconut source)
    priority: _coconut_typevar_P_4,  #211 (line in Coconut source)
    val: _coconut_typevar_V_4,  #212 (line in Coconut source)
    queue: OrdPSQ[_coconut_typevar_K2_0, _coconut_typevar_P2_0, _coconut_typevar_V2_0]  #213 (line in Coconut source)
    ) -> OrdPSQ[_coconut.Union[_coconut_typevar_K_3, _coconut_typevar_K2_0], _coconut.Union[_coconut_typevar_P_4, _coconut_typevar_P2_0], _coconut.Union[_coconut_typevar_V_4, _coconut_typevar_V2_0]]:  #214 (line in Coconut source)
    """
    insert :: (Ord k, Ord p) => k -> p -> v -> OrdPSQ k p v -> OrdPSQ k p v
    -- replaces the priority and value of key, if it's there already
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(OrdPSQ)(_insert(key, priority, val, queue.tree))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #209 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #222 (line in Coconut source)
_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #222 (line in Coconut source)
_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #222 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def delete(key: T.Any, queue: OrdPSQ[_coconut_typevar_K_4, _coconut_typevar_P_5, _coconut_typevar_V_5]) -> OrdPSQ[_coconut_typevar_K_4, _coconut_typevar_P_5, _coconut_typevar_V_5]:  #222 (line in Coconut source)
    """
    delete :: (Ord k, Ord p) => k -> OrdPSQ k p v -> OrdPSQ k p v
    """  #225 (line in Coconut source)
    if key in queue:  #226 (line in Coconut source)
        return _coconut_tail_call_of(OrdPSQ)(_delete(key, queue.tree))  #226 (line in Coconut source)
    return queue  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #222 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def deleteMin(queue: OrdPSQ[_coconut_typevar_K_5, _coconut_typevar_P_6, _coconut_typevar_V_6]) -> OrdPSQ[_coconut_typevar_K_5, _coconut_typevar_P_6, _coconut_typevar_V_6]:  #229 (line in Coconut source)
    """
    deleteMin :: (Ord k, Ord p) => OrdPSQ k p v -> OrdPSQ k p v
    """  #232 (line in Coconut source)
    if queue.tree is None:  #233 (line in Coconut source)
        return queue  #233 (line in Coconut source)
    return _coconut_tail_call_of(OrdPSQ)(_delete(queue.tree[6][1], queue.tree))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #229 (line in Coconut source)


if TYPE_CHECKING:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    def _changed(item: Maybe[T.Any], rest: OrdPSQ) -> T.Any:  #236 (line in Coconut source)
        # (the rest of a queue, with an element if there is one)
        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #236 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(item, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #236 (line in Coconut source)
                pass  #236 (line in Coconut source)
            else:  #236 (line in Coconut source)
                _coconut.match_must_be_total(item)  #236 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #239 (line in Coconut source)
        if _coconut.is_instance(item, _coconut_case_instance_0):  #239 (line in Coconut source)
            return rest  #239 (line in Coconut source)
        if _coconut.isinstance(item, Just):  #240 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(item))[0]  #240 (line in Coconut source)
            return _put(rest, _coconut_case_item_0)  #240 (line in Coconut source)


        raise _coconut.NotImplementedError  #236 (line in Coconut source)
else:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    @_coconut_match_params('1 item, rest', {"item": 'Maybe[T.Any]', "rest": 'OrdPSQ', "return": 'T.Any'})  #236 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #236 (line in Coconut source)
        if not _coconut_match_check_2:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #239 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #239 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_7  #239 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_2 = True  #239 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #239 (line in Coconut source)
                        _coconut_match_check_2 = None  #239 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #239 (line in Coconut source)
            if _coconut_match_check_2:  #239 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #239 (line in Coconut source)

                return rest  #239 (line in Coconut source)

        if not _coconut_match_check_2:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #240 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #240 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_10  #240 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #240 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_11[0]  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_2 = True  #240 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #240 (line in Coconut source)
                        _coconut_match_check_2 = None  #240 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #240 (line in Coconut source)
            if _coconut_match_check_2:  #240 (line in Coconut source)
                item = _coconut_match_set_name_item  #240 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #240 (line in Coconut source)

                return _coconut_tail_call_of(_put)(rest, item)  #240 (line in Coconut source)



        if not _coconut_match_check_2:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #236 (line in Coconut source)




@_coconut_tco  #243 (line in Coconut source)
def _put(queue: OrdPSQ, item: T.Any) -> OrdPSQ:  #243 (line in Coconut source)
    return _coconut_tail_call_of(OrdPSQ)(  #243 (line in Coconut source)
        _insert(item[0], item[1], item[2], queue.tree))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #243 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #248 (line in Coconut source)
_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #248 (line in Coconut source)
_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #248 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #248 (line in Coconut source)
_coconut_typevar_K2_1 = _coconut.typing.TypeVar("_coconut_typevar_K2_1", infer_variance=True)  #248 (line in Coconut source)
_coconut_typevar_P2_1 = _coconut.typing.TypeVar("_coconut_typevar_P2_1", infer_variance=True)  #248 (line in Coconut source)
_coconut_typevar_V2_1 = _coconut.typing.TypeVar("_coconut_typevar_V2_1", infer_variance=True)  #248 (line in Coconut source)

def alter(  #248 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[(_coconut.typing.Tuple[_coconut_typevar_P_7, _coconut_typevar_V_7])]], (_coconut.typing.Tuple[_coconut_typevar_B_0, Maybe[(_coconut.typing.Tuple[_coconut_typevar_P2_1, _coconut_typevar_V2_1])]])],  #249 (line in Coconut source)
    key: _coconut_typevar_K2_1,  #250 (line in Coconut source)
    queue: OrdPSQ[_coconut_typevar_K_6, _coconut_typevar_P_7, _coconut_typevar_V_7]) -> (  #251 (line in Coconut source)
    _coconut.typing.Tuple[_coconut_typevar_B_0, OrdPSQ[_coconut.Union[_coconut_typevar_K_6, _coconut_typevar_K2_1], _coconut.Union[_coconut_typevar_P_7, _coconut_typevar_P2_1], _coconut.Union[_coconut_typevar_V_7, _coconut_typevar_V2_1]]]):  #252 (line in Coconut source)
    """
    alter :: (Ord k, Ord p) => (Maybe (p, v) -> (b, Maybe (p, v))) -> k -> OrdPSQ k p v -> (b, OrdPSQ k p v)
    -- inserts, changes, or deletes key, giving another result as well
    """  #256 (line in Coconut source)
    _coconut_where_extra_0, _coconut_where_new_0 = T.cast(T.Any, func(lookup(key, queue)))  #258 (line in Coconut source)


    return (_coconut_where_extra_0, _changed(fmap(lambda rest: (key, *rest), _coconut_where_new_0), delete(key, queue)))  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alter)  #248 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_K2_2 = _coconut.typing.TypeVar("_coconut_typevar_K2_2", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_P2_2 = _coconut.typing.TypeVar("_coconut_typevar_P2_2", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_V2_2 = _coconut.typing.TypeVar("_coconut_typevar_V2_2", infer_variance=True)  #261 (line in Coconut source)

def alterMin(  #261 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[(_coconut.typing.Tuple[_coconut_typevar_K_7, _coconut_typevar_P_8, _coconut_typevar_V_8])]], (_coconut.typing.Tuple[_coconut_typevar_B_1, Maybe[(_coconut.typing.Tuple[_coconut_typevar_K2_2, _coconut_typevar_P2_2, _coconut_typevar_V2_2])]])],  #262 (line in Coconut source)
    queue: OrdPSQ[_coconut_typevar_K_7, _coconut_typevar_P_8, _coconut_typevar_V_8]) -> (  #263 (line in Coconut source)
    _coconut.typing.Tuple[_coconut_typevar_B_1, OrdPSQ[_coconut.Union[_coconut_typevar_K_7, _coconut_typevar_K2_2], _coconut.Union[_coconut_typevar_P_8, _coconut_typevar_P2_2], _coconut.Union[_coconut_typevar_V_8, _coconut_typevar_V2_2]]]):  #264 (line in Coconut source)
    """
    alterMin :: (Ord k, Ord p) => (Maybe (k, p, v) -> (b, Maybe (k, p, v))) -> OrdPSQ k p v -> (b, OrdPSQ k p v)
    -- changes (or deletes) the element with the smallest priority
    """  #268 (line in Coconut source)
    _coconut_where_extra_1, _coconut_where_new_1 = T.cast(T.Any, func(findMin(queue)))  #270 (line in Coconut source)


    return (_coconut_where_extra_1, _changed(_coconut_where_new_1, deleteMin(queue)))  #269 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterMin)  #261 (line in Coconut source)


_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #273 (line in Coconut source)
_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #273 (line in Coconut source)
_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #273 (line in Coconut source)

def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_K_8, _coconut_typevar_P_9, _coconut_typevar_V_9])]) -> OrdPSQ[_coconut_typevar_K_8, _coconut_typevar_P_9, _coconut_typevar_V_9]:  #273 (line in Coconut source)
    """
    fromList :: (Ord k, Ord p) => [(k, p, v)] -> OrdPSQ k p v
    -- (the last of the elements with the same key counts)
    """  #277 (line in Coconut source)
    return reduce(_put, items, empty)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #273 (line in Coconut source)


_coconut_typevar_K_9 = _coconut.typing.TypeVar("_coconut_typevar_K_9", infer_variance=True)  #281 (line in Coconut source)
_coconut_typevar_P_10 = _coconut.typing.TypeVar("_coconut_typevar_P_10", infer_variance=True)  #281 (line in Coconut source)
_coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #281 (line in Coconut source)

def toList(queue: OrdPSQ[_coconut_typevar_K_9, _coconut_typevar_P_10, _coconut_typevar_V_10]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_K_9, _coconut_typevar_P_10, _coconut_typevar_V_10])]:  #281 (line in Coconut source)
    """
    toList :: OrdPSQ k p v -> [(k, p, v)]
    """  #284 (line in Coconut source)
    return list(queue)  #285 (line in Coconut source)


#: toAscList :: OrdPSQ k p v -> [(k, p, v)]
#: -- ordered by key, as toList is here
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #281 (line in Coconut source)


toAscList = toList  #290 (line in Coconut source)


_coconut_typevar_K_10 = _coconut.typing.TypeVar("_coconut_typevar_K_10", infer_variance=True)  #293 (line in Coconut source)

def keys(queue: OrdPSQ[_coconut_typevar_K_10, T.Any, T.Any]) -> T.List[_coconut_typevar_K_10]:  #293 (line in Coconut source)
    """
    keys :: OrdPSQ k p v -> [k]
    """  #296 (line in Coconut source)
    return [k for k, _, _v in queue]  #297 (line in Coconut source)


# Views:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #293 (line in Coconut source)


_coconut_typevar_K_11 = _coconut.typing.TypeVar("_coconut_typevar_K_11", infer_variance=True)  #303 (line in Coconut source)
_coconut_typevar_P_11 = _coconut.typing.TypeVar("_coconut_typevar_P_11", infer_variance=True)  #303 (line in Coconut source)
_coconut_typevar_V_11 = _coconut.typing.TypeVar("_coconut_typevar_V_11", infer_variance=True)  #303 (line in Coconut source)
_coconut_typevar_K2_3 = _coconut.typing.TypeVar("_coconut_typevar_K2_3", infer_variance=True)  #303 (line in Coconut source)
_coconut_typevar_P2_3 = _coconut.typing.TypeVar("_coconut_typevar_P2_3", infer_variance=True)  #303 (line in Coconut source)
_coconut_typevar_V2_3 = _coconut.typing.TypeVar("_coconut_typevar_V2_3", infer_variance=True)  #303 (line in Coconut source)

def insertView(  #303 (line in Coconut source)
    key: _coconut_typevar_K_11,  #304 (line in Coconut source)
    priority: _coconut_typevar_P_11,  #305 (line in Coconut source)
    val: _coconut_typevar_V_11,  #306 (line in Coconut source)
    queue: OrdPSQ[_coconut_typevar_K2_3, _coconut_typevar_P2_3, _coconut_typevar_V2_3]) -> (  #307 (line in Coconut source)
    _coconut.typing.Tuple[Maybe[(_coconut.typing.Tuple[_coconut_typevar_P2_3, _coconut_typevar_V2_3])], OrdPSQ[_coconut.Union[_coconut_typevar_K_11, _coconut_typevar_K2_3], _coconut.Union[_coconut_typevar_P_11, _coconut_typevar_P2_3], _coconut.Union[_coconut_typevar_V_11, _coconut_typevar_V2_3]]]):  #308 (line in Coconut source)
    """
    insertView :: (Ord k, Ord p) => k -> p -> v -> OrdPSQ k p v -> (Maybe (p, v), OrdPSQ k p v)
    -- insert, with the priority and the value that it replaced
    """  #312 (line in Coconut source)
    return (lookup(T.cast(T.Any, key), queue), insert(key, priority, val, queue))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertView)  #303 (line in Coconut source)


_coconut_typevar_K_12 = _coconut.typing.TypeVar("_coconut_typevar_K_12", infer_variance=True)  #316 (line in Coconut source)
_coconut_typevar_P_12 = _coconut.typing.TypeVar("_coconut_typevar_P_12", infer_variance=True)  #316 (line in Coconut source)
_coconut_typevar_V_12 = _coconut.typing.TypeVar("_coconut_typevar_V_12", infer_variance=True)  #316 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def deleteView(  #316 (line in Coconut source)
    key: T.Any,  #317 (line in Coconut source)
    queue: OrdPSQ[_coconut_typevar_K_12, _coconut_typevar_P_12, _coconut_typevar_V_12]  #318 (line in Coconut source)
    ) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_P_12, _coconut_typevar_V_12, OrdPSQ[_coconut_typevar_K_12, _coconut_typevar_P_12, _coconut_typevar_V_12]])]:  #319 (line in Coconut source)
    """
    deleteView :: (Ord k, Ord p) => k -> OrdPSQ k p v -> Maybe (p, v, OrdPSQ k p v)
    """  #322 (line in Coconut source)
    _coconut_where_node_2 = _find(key, queue.tree)  #324 (line in Coconut source)


    if _coconut_where_node_2 is None:  #323 (line in Coconut source)
        return nothing  #323 (line in Coconut source)
    return _coconut_tail_call_of(Just)((_coconut_where_node_2[2], _coconut_where_node_2[3], delete(key, queue)))  #323 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteView)  #316 (line in Coconut source)


_coconut_typevar_K_13 = _coconut.typing.TypeVar("_coconut_typevar_K_13", infer_variance=True)  #327 (line in Coconut source)
_coconut_typevar_P_13 = _coconut.typing.TypeVar("_coconut_typevar_P_13", infer_variance=True)  #327 (line in Coconut source)
_coconut_typevar_V_13 = _coconut.typing.TypeVar("_coconut_typevar_V_13", infer_variance=True)  #327 (line in Coconut source)

@_coconut_tco  #331 (line in Coconut source)
def minView(queue: OrdPSQ[_coconut_typevar_K_13, _coconut_typevar_P_13, _coconut_typevar_V_13]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_K_13, _coconut_typevar_P_13, _coconut_typevar_V_13, OrdPSQ[_coconut_typevar_K_13, _coconut_typevar_P_13, _coconut_typevar_V_13]])]:  #327 (line in Coconut source)
    """
    minView :: (Ord k, Ord p) => OrdPSQ k p v -> Maybe (k, p, v, OrdPSQ k p v)
    -- the element with the smallest priority, and the rest
    """  #331 (line in Coconut source)
    _coconut_where_found_0: T.Any = findMin(queue)  #333 (line in Coconut source)


    if (isinstance)(_coconut_where_found_0, Nothing):  #332 (line in Coconut source)
        return nothing  #332 (line in Coconut source)
    return _coconut_tail_call_of(Just)((*_coconut_where_found_0.x, deleteMin(queue)))  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #327 (line in Coconut source)


_coconut_typevar_K_14 = _coconut.typing.TypeVar("_coconut_typevar_K_14", infer_variance=True)  #336 (line in Coconut source)
_coconut_typevar_P_14 = _coconut.typing.TypeVar("_coconut_typevar_P_14", infer_variance=True)  #336 (line in Coconut source)
_coconut_typevar_V_14 = _coconut.typing.TypeVar("_coconut_typevar_V_14", infer_variance=True)  #336 (line in Coconut source)

def atMostView(  #336 (line in Coconut source)
    limit: T.Any,  #337 (line in Coconut source)
    queue: OrdPSQ[_coconut_typevar_K_14, _coconut_typevar_P_14, _coconut_typevar_V_14]) -> (  #338 (line in Coconut source)
    _coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[_coconut_typevar_K_14, _coconut_typevar_P_14, _coconut_typevar_V_14])], OrdPSQ[_coconut_typevar_K_14, _coconut_typevar_P_14, _coconut_typevar_V_14]]):  #339 (line in Coconut source)
    """
    atMostView :: (Ord k, Ord p) => p -> OrdPSQ k p v -> ([(k, p, v)], OrdPSQ k p v)
    -- the elements whose priority is at most limit, in order, and the rest
    """  #343 (line in Coconut source)
    _coconut_where_taken_0 = (list)(unfold(_coconut_partial(_next_due, limit), queue))  #345 (line in Coconut source)


    return ([item for item, _ in _coconut_where_taken_0], _coconut_where_taken_0[-1][1] if _coconut_where_taken_0 else queue)  #344 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(atMostView)  #336 (line in Coconut source)


def _next_due(limit: T.Any, queue: OrdPSQ[T.Any, T.Any, T.Any]) -> T.Any:  #348 (line in Coconut source)
    _coconut_where_found_1: T.Any = findMin(queue)  #353 (line in Coconut source)
    _coconut_where_rest_0 = deleteMin(queue)  #354 (line in Coconut source)


    # Traversals:


    return (((_coconut_where_found_1.x, _coconut_where_rest_0), _coconut_where_rest_0) if  #349 (line in Coconut source)
        (isinstance)(_coconut_where_found_1, Just) and _coconut_where_found_1.x[1] <= limit  #350 (line in Coconut source)
        else None)  #351 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_due)  #348 (line in Coconut source)


_coconut_typevar_K_15 = _coconut.typing.TypeVar("_coconut_typevar_K_15", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_P_15 = _coconut.typing.TypeVar("_coconut_typevar_P_15", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_V_15 = _coconut.typing.TypeVar("_coconut_typevar_V_15", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #360 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_K_15, _coconut_typevar_P_15, _coconut_typevar_V_15], _coconut_typevar_W_0], queue: OrdPSQ[_coconut_typevar_K_15, _coconut_typevar_P_15, _coconut_typevar_V_15]) -> OrdPSQ[_coconut_typevar_K_15, _coconut_typevar_P_15, _coconut_typevar_W_0]:  #360 (line in Coconut source)
    """
    map :: (k -> p -> v -> w) -> OrdPSQ k p v -> OrdPSQ k p w
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(OrdPSQ)(_mapped(func, queue.tree))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #360 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def unsafeMapMonotonic(  #367 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #368 (line in Coconut source)
    queue: OrdPSQ[T.Any, T.Any, T.Any]  #369 (line in Coconut source)
    ) -> OrdPSQ[T.Any, T.Any, T.Any]:  #370 (line in Coconut source)
    """
    unsafeMapMonotonic :: (k -> p -> v -> (q, w)) -> OrdPSQ k p v -> OrdPSQ k q w
    -- changes the priorities too (safely, here)
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(((k, *func(k, p, v)) for k, p, v in queue))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeMapMonotonic)  #367 (line in Coconut source)


_coconut_typevar_K_16 = _coconut.typing.TypeVar("_coconut_typevar_K_16", infer_variance=True)  #378 (line in Coconut source)
_coconut_typevar_P_16 = _coconut.typing.TypeVar("_coconut_typevar_P_16", infer_variance=True)  #378 (line in Coconut source)
_coconut_typevar_V_16 = _coconut.typing.TypeVar("_coconut_typevar_V_16", infer_variance=True)  #378 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #378 (line in Coconut source)

def fold_(func: _coconut.typing.Callable[[_coconut_typevar_K_16, _coconut_typevar_P_16, _coconut_typevar_V_16, _coconut_typevar_A_0], _coconut_typevar_A_0], init: _coconut_typevar_A_0, queue: OrdPSQ[_coconut_typevar_K_16, _coconut_typevar_P_16, _coconut_typevar_V_16]) -> _coconut_typevar_A_0:  #378 (line in Coconut source)
    """
    fold' :: (k -> p -> v -> a -> a) -> a -> OrdPSQ k p v -> a
    """  #381 (line in Coconut source)
    return reduce(lambda acc, item: func(item[0], item[1], item[2], acc), queue, init)  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold_)  #378 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def valid(queue: OrdPSQ[T.Any, T.Any, T.Any]) -> bool:  #385 (line in Coconut source)
    """
    valid :: (Ord k, Ord p) => OrdPSQ k p v -> Bool
    -- whether the tree inside is ordered and balanced
    """  #389 (line in Coconut source)
    _coconut_where_ks_0 = keys(queue)  #391 (line in Coconut source)


    if TYPE_CHECKING:  #390 (line in Coconut source)
        return _coconut_where_ks_0 == sorted(set(_coconut_where_ks_0)) and _valid(queue.tree)  #390 (line in Coconut source)
    else:  #390 (line in Coconut source)
        _coconut_tail_operand_0 = _coconut_where_ks_0 == sorted(set(_coconut_where_ks_0))  #390 (line in Coconut source)
        if not _coconut_tail_operand_0:  #390 (line in Coconut source)
            return _coconut_tail_operand_0  #390 (line in Coconut source)
        return _coconut_tail_call_of(_valid)(queue.tree)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid)  #385 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def _valid(node: _Node) -> bool:  #394 (line in Coconut source)
    while True:  #394 (line in Coconut source)
        if node is None:  #395 (line in Coconut source)
            return True  #396 (line in Coconut source)
        left, right = _count(node[4]), _count(node[5])  #397 (line in Coconut source)
        if TYPE_CHECKING:  #398 (line in Coconut source)
            return ((left + right <= 1 or (left <= 3 * right and right <= 3 * left))  #399 (line in Coconut source)
                and node == _node(*node[1:6])  #400 (line in Coconut source)
                and _valid(node[4])  #401 (line in Coconut source)
                and _valid(node[5]))  #402 (line in Coconut source)
        else:  #399 (line in Coconut source)
            if not (left + right <= 1):  #399 (line in Coconut source)
                _coconut_tail_operand_1 = left <= 3 * right  #399 (line in Coconut source)
                if not _coconut_tail_operand_1:  #399 (line in Coconut source)
                    return _coconut_tail_operand_1  #399 (line in Coconut source)
                _coconut_tail_operand_1 = right <= 3 * left  #399 (line in Coconut source)
                if not _coconut_tail_operand_1:  #399 (line in Coconut source)
                    return _coconut_tail_operand_1  #399 (line in Coconut source)
            _coconut_tail_operand_1 = node == _node(*node[1:6])  #400 (line in Coconut source)
            if not _coconut_tail_operand_1:  #401 (line in Coconut source)
                return _coconut_tail_operand_1  #401 (line in Coconut source)
            _coconut_tail_operand_1 = _valid(node[4])  #401 (line in Coconut source)
            if not _coconut_tail_operand_1:  #402 (line in Coconut source)
                return _coconut_tail_operand_1  #402 (line in Coconut source)
            try:  #402 (line in Coconut source)
                _coconut_tre_check_0 = _valid is _coconut_recursive_func_2  #402 (line in Coconut source)
            except _coconut.NameError:  #402 (line in Coconut source)
                _coconut_tre_check_0 = False  #402 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #402 (line in Coconut source)
                (node,) = (node[5],)  #402 (line in Coconut source)
                continue  #402 (line in Coconut source)
            else:  #402 (line in Coconut source)
                return _coconut_tail_call_of(_valid)(node[5])  #402 (line in Coconut source)
        return None  #394 (line in Coconut source)


_coconut_recursive_func_2 = _valid  #394 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_valid)  #394 (line in Coconut source)


__all__ = [  #406 (line in Coconut source)
    "OrdPSQ",  #407 (line in Coconut source)
    "empty",  #408 (line in Coconut source)
    "null",  #409 (line in Coconut source)
    "size",  #410 (line in Coconut source)
    "member",  #411 (line in Coconut source)
    "lookup",  #412 (line in Coconut source)
    "findMin",  #413 (line in Coconut source)
    "singleton",  #414 (line in Coconut source)
    "insert",  #415 (line in Coconut source)
    "delete",  #416 (line in Coconut source)
    "deleteMin",  #417 (line in Coconut source)
    "alter",  #418 (line in Coconut source)
    "alterMin",  #419 (line in Coconut source)
    "fromList",  #420 (line in Coconut source)
    "toList",  #421 (line in Coconut source)
    "toAscList",  #422 (line in Coconut source)
    "keys",  #423 (line in Coconut source)
    "insertView",  #424 (line in Coconut source)
    "deleteView",  #425 (line in Coconut source)
    "minView",  #426 (line in Coconut source)
    "atMostView",  #427 (line in Coconut source)
    "map",  #428 (line in Coconut source)
    "unsafeMapMonotonic",  #429 (line in Coconut source)
    "fold_",  #430 (line in Coconut source)
    "valid"]  #431 (line in Coconut source)
