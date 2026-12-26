#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5fedb3de

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Data/Graph/Inductive/Query/DFS.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.Inductive.Query.DFS: depth-first search and what it's used for.

The names of the searches are made of what they follow (nothing for edges, u
for edges in either direction, r for edges backwards, x for what a function
says), df, what they give (s for a list and f for a forest), With if they take
a function that makes the results from the contexts, and _ (' in Haskell) if
they go through the whole graph rather than starting from some nodes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Data.Graph.Inductive.Basic import postorderF  #14 (line in Coconut source)
from prelude.Data.Graph.Inductive.Basic import preorderF  #14 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Context  #15 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Gr  #15 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import edges  #15 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import lab_  #15 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import mkGraph  #15 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import neighbors_  #15 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import node_  #15 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import nodes  #15 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import pre_  #15 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import suc_  #15 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.Thread import depthFirst  #27 (line in Coconut source)
from prelude.Data.Tree import Node  #28 (line in Coconut source)
from prelude.Data.Tree import flatten  #28 (line in Coconut source)


#: type CFun a b c = Context a b -> c
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #32 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    CFun = _coconut.TypeAliasType("CFun", '_coconut.typing.Callable[[Context[_coconut_typevar_A_0, _coconut_typevar_B_0]], _coconut_typevar_C_0]', type_params=(_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_0,))  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    CFun = _coconut_type_alias('CFun', '_coconut.typing.Callable[[Context[_coconut_typevar_A_0, _coconut_typevar_B_0]], _coconut_typevar_C_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_0,))  #32 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    _Graph = _coconut.TypeAliasType("_Graph", 'Gr[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _Graph = _coconut_type_alias('_Graph', 'Gr[T.Any, T.Any]', _coconut.globals())  #33 (line in Coconut source)



# The most general searches:


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #39 (line in Coconut source)

def _trees(results: _coconut.typing.Sequence[Maybe[Node[_coconut_typevar_C_1]]]) -> T.List[Node[_coconut_typevar_C_1]]:  #39 (line in Coconut source)
    return [r.x for r in results if (isinstance)(r, Just)]  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trees)  #39 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def xdffWith(  #44 (line in Coconut source)
    direction: CFun[_coconut_typevar_A_1, _coconut_typevar_B_1, T.List[int]],  #45 (line in Coconut source)
    func: CFun[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_C_2],  #46 (line in Coconut source)
    vs: _coconut.typing.Iterable[int],  #47 (line in Coconut source)
    g: Gr[_coconut_typevar_A_1, _coconut_typevar_B_1]  #48 (line in Coconut source)
    ) -> T.List[Node[_coconut_typevar_C_2]]:  #49 (line in Coconut source)
    """
    xdffWith :: Graph gr => CFun a b [Node] -> CFun a b c -> [Node] -> gr a b -> [Tree c]
    -- a forest of the results of func for vs and the nodes they lead to,
    --  where direction gives the nodes to go to from each one. The contexts
    --  only have edges to nodes that haven't been visited yet
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(depthFirst)(direction, lambda c, ts: Node(func(c), ts), _trees, vs, g)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xdffWith)  #44 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def xdfsWith(  #59 (line in Coconut source)
    direction: CFun[_coconut_typevar_A_2, _coconut_typevar_B_2, T.List[int]],  #60 (line in Coconut source)
    func: CFun[_coconut_typevar_A_2, _coconut_typevar_B_2, _coconut_typevar_C_3],  #61 (line in Coconut source)
    vs: _coconut.typing.Iterable[int],  #62 (line in Coconut source)
    g: Gr[_coconut_typevar_A_2, _coconut_typevar_B_2]  #63 (line in Coconut source)
    ) -> T.List[_coconut_typevar_C_3]:  #64 (line in Coconut source)
    """
    xdfsWith :: Graph gr => CFun a b [Node] -> CFun a b c -> [Node] -> gr a b -> [c]
    xdfsWith d f vs = preorderF . xdffWith d f vs
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(preorderF)(xdffWith(direction, func, vs, g))  #69 (line in Coconut source)


# Following edges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xdfsWith)  #59 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def dfsWith(func: CFun[_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_C_4], vs: _coconut.typing.Iterable[int], g: Gr[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> T.List[_coconut_typevar_C_4]:  #75 (line in Coconut source)
    """
    dfsWith :: Graph gr => CFun a b c -> [Node] -> gr a b -> [c]
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(xdfsWith)(suc_, func, vs, g)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfsWith)  #75 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def dfsWith_(func: CFun[_coconut_typevar_A_4, _coconut_typevar_B_4, _coconut_typevar_C_5], g: Gr[_coconut_typevar_A_4, _coconut_typevar_B_4]) -> T.List[_coconut_typevar_C_5]:  #82 (line in Coconut source)
    """
    dfsWith' :: Graph gr => CFun a b c -> gr a b -> [c]
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(dfsWith)(func, nodes(g), g)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfsWith_)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def dfs(vs: _coconut.typing.Iterable[int], g: _Graph) -> T.List[int]:  #89 (line in Coconut source)
    """
    dfs :: Graph gr => [Node] -> gr a b -> [Node]
    -- the nodes that vs lead to, in the order that they're visited
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(dfsWith)(node_, vs, g)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfs)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def dfs_(g: _Graph) -> T.List[int]:  #97 (line in Coconut source)
    """
    dfs' :: Graph gr => gr a b -> [Node]
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(dfsWith_)(node_, g)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfs_)  #97 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def dffWith(func: CFun[_coconut_typevar_A_5, _coconut_typevar_B_5, _coconut_typevar_C_6], vs: _coconut.typing.Iterable[int], g: Gr[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> T.List[Node[_coconut_typevar_C_6]]:  #104 (line in Coconut source)
    """
    dffWith :: Graph gr => CFun a b c -> [Node] -> gr a b -> [Tree c]
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(xdffWith)(suc_, func, vs, g)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dffWith)  #104 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def dffWith_(func: CFun[_coconut_typevar_A_6, _coconut_typevar_B_6, _coconut_typevar_C_7], g: Gr[_coconut_typevar_A_6, _coconut_typevar_B_6]) -> T.List[Node[_coconut_typevar_C_7]]:  #111 (line in Coconut source)
    """
    dffWith' :: Graph gr => CFun a b c -> gr a b -> [Tree c]
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(dffWith)(func, nodes(g), g)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dffWith_)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def dff(vs: _coconut.typing.Iterable[int], g: _Graph) -> T.List[Node[int]]:  #118 (line in Coconut source)
    """
    dff :: Graph gr => [Node] -> gr a b -> [Tree Node]
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(dffWith)(node_, vs, g)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dff)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def dff_(g: _Graph) -> T.List[Node[int]]:  #125 (line in Coconut source)
    """
    dff' :: Graph gr => gr a b -> [Tree Node]
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(dffWith_)(node_, g)  #129 (line in Coconut source)


# Following edges in either direction:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dff_)  #125 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def udfs(vs: _coconut.typing.Iterable[int], g: _Graph) -> T.List[int]:  #135 (line in Coconut source)
    """
    udfs :: Graph gr => [Node] -> gr a b -> [Node]
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(xdfsWith)(neighbors_, node_, vs, g)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(udfs)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def udfs_(g: _Graph) -> T.List[int]:  #142 (line in Coconut source)
    """
    udfs' :: Graph gr => gr a b -> [Node]
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(udfs)(nodes(g), g)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(udfs_)  #142 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def udffWith(func: CFun[_coconut_typevar_A_7, _coconut_typevar_B_7, _coconut_typevar_C_8], vs: _coconut.typing.Iterable[int], g: Gr[_coconut_typevar_A_7, _coconut_typevar_B_7]) -> T.List[Node[_coconut_typevar_C_8]]:  #149 (line in Coconut source)
    """
    udffWith :: Graph gr => CFun a b c -> [Node] -> gr a b -> [Tree c]
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(xdffWith)(neighbors_, func, vs, g)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(udffWith)  #149 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_C_9 = _coconut.typing.TypeVar("_coconut_typevar_C_9", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def udffWith_(func: CFun[_coconut_typevar_A_8, _coconut_typevar_B_8, _coconut_typevar_C_9], g: Gr[_coconut_typevar_A_8, _coconut_typevar_B_8]) -> T.List[Node[_coconut_typevar_C_9]]:  #156 (line in Coconut source)
    """
    udffWith' :: Graph gr => CFun a b c -> gr a b -> [Tree c]
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(udffWith)(func, nodes(g), g)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(udffWith_)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def udff(vs: _coconut.typing.Iterable[int], g: _Graph) -> T.List[Node[int]]:  #163 (line in Coconut source)
    """
    udff :: Graph gr => [Node] -> gr a b -> [Tree Node]
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(udffWith)(node_, vs, g)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(udff)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def udff_(g: _Graph) -> T.List[Node[int]]:  #170 (line in Coconut source)
    """
    udff' :: Graph gr => gr a b -> [Tree Node]
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(udffWith_)(node_, g)  #174 (line in Coconut source)


# Following edges backwards:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(udff_)  #170 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def rdfs(vs: _coconut.typing.Iterable[int], g: _Graph) -> T.List[int]:  #180 (line in Coconut source)
    """
    rdfs :: Graph gr => [Node] -> gr a b -> [Node]
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(xdfsWith)(pre_, node_, vs, g)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rdfs)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def rdfs_(g: _Graph) -> T.List[int]:  #187 (line in Coconut source)
    """
    rdfs' :: Graph gr => gr a b -> [Node]
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(rdfs)(nodes(g), g)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rdfs_)  #187 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #194 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #194 (line in Coconut source)
_coconut_typevar_C_10 = _coconut.typing.TypeVar("_coconut_typevar_C_10", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def rdffWith(func: CFun[_coconut_typevar_A_9, _coconut_typevar_B_9, _coconut_typevar_C_10], vs: _coconut.typing.Iterable[int], g: Gr[_coconut_typevar_A_9, _coconut_typevar_B_9]) -> T.List[Node[_coconut_typevar_C_10]]:  #194 (line in Coconut source)
    """
    rdffWith :: Graph gr => CFun a b c -> [Node] -> gr a b -> [Tree c]
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(xdffWith)(pre_, func, vs, g)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rdffWith)  #194 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_C_11 = _coconut.typing.TypeVar("_coconut_typevar_C_11", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def rdffWith_(func: CFun[_coconut_typevar_A_10, _coconut_typevar_B_10, _coconut_typevar_C_11], g: Gr[_coconut_typevar_A_10, _coconut_typevar_B_10]) -> T.List[Node[_coconut_typevar_C_11]]:  #201 (line in Coconut source)
    """
    rdffWith' :: Graph gr => CFun a b c -> gr a b -> [Tree c]
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(rdffWith)(func, nodes(g), g)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rdffWith_)  #201 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def rdff(vs: _coconut.typing.Iterable[int], g: _Graph) -> T.List[Node[int]]:  #208 (line in Coconut source)
    """
    rdff :: Graph gr => [Node] -> gr a b -> [Tree Node]
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(rdffWith)(node_, vs, g)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rdff)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def rdff_(g: _Graph) -> T.List[Node[int]]:  #215 (line in Coconut source)
    """
    rdff' :: Graph gr => gr a b -> [Tree Node]
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(rdffWith_)(node_, g)  #219 (line in Coconut source)


# Applications:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rdff_)  #215 (line in Coconut source)


def topsort(g: _Graph) -> T.List[int]:  #225 (line in Coconut source)
    """
    topsort :: Graph gr => gr a b -> [Node]
    -- every node comes before those it has edges to (if there are no cycles)
    """  #229 (line in Coconut source)
    return postorderF(dff_(g))[::-1]  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topsort)  #225 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #233 (line in Coconut source)

def topsort_(g: Gr[_coconut_typevar_A_11, T.Any]) -> T.List[_coconut_typevar_A_11]:  #233 (line in Coconut source)
    """
    topsort' :: Graph gr => gr a b -> [a]
    -- the labels of topsort's nodes
    """  #237 (line in Coconut source)
    return postorderF(dffWith_(lab_, g))[::-1]  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topsort_)  #233 (line in Coconut source)


def scc(g: _Graph) -> T.List[T.List[int]]:  #241 (line in Coconut source)
    """
    scc :: Graph gr => gr a b -> [[Node]]
    -- the strongly connected components, whose nodes all lead to each other
    """  #245 (line in Coconut source)
    return [flatten(tree) for tree in rdff(topsort(g), g)]  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scc)  #241 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def reachable(v: int, g: _Graph) -> T.List[int]:  #249 (line in Coconut source)
    """
    reachable :: Graph gr => Node -> gr a b -> [Node]
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(dfs)([v,], g)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachable)  #249 (line in Coconut source)


def components(g: _Graph) -> T.List[T.List[int]]:  #256 (line in Coconut source)
    """
    components :: Graph gr => gr a b -> [[Node]]
    -- the parts of the graph with no edges between them
    """  #260 (line in Coconut source)
    return [flatten(tree) for tree in udff_(g)]  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(components)  #256 (line in Coconut source)


def noComponents(g: _Graph) -> int:  #264 (line in Coconut source)
    """
    noComponents :: Graph gr => gr a b -> Int
    """  #267 (line in Coconut source)
    return len(udff_(g))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noComponents)  #264 (line in Coconut source)


def isConnected(g: _Graph) -> bool:  #271 (line in Coconut source)
    """
    isConnected :: Graph gr => gr a b -> Bool
    """  #274 (line in Coconut source)
    return noComponents(g) == 1  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isConnected)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def condensation(g: _Graph) -> Gr[T.List[int], Unit]:  #278 (line in Coconut source)
    """
    condensation :: Graph gr => gr a b -> gr [Node] ()
    -- the graph of the strongly connected components, numbered from 1
    """  #282 (line in Coconut source)
    _coconut_where_vs_0 = (list)(enumerate(scc(g), 1))  #291 (line in Coconut source)
    _coconut_where_number_0 = {v: n for n, component in _coconut_where_vs_0 for v in component}  #292 (line in Coconut source)


    return _coconut_tail_call_of(mkGraph)(  #283 (line in Coconut source)
        _coconut_where_vs_0, [  #284 (line in Coconut source)
            (c, d, ())  #286 (line in Coconut source)
            for c, d in dict.fromkeys(((_coconut_where_number_0[v], _coconut_where_number_0[w]) for v, w in edges(g)))  #287 (line in Coconut source)
            if c != d])  #288 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(condensation)  #278 (line in Coconut source)


__all__ = [  #295 (line in Coconut source)
    "CFun",  #296 (line in Coconut source)
    "xdffWith",  #297 (line in Coconut source)
    "xdfsWith",  #298 (line in Coconut source)
    "dfsWith",  #299 (line in Coconut source)
    "dfsWith_",  #300 (line in Coconut source)
    "dfs",  #301 (line in Coconut source)
    "dfs_",  #302 (line in Coconut source)
    "dffWith",  #303 (line in Coconut source)
    "dffWith_",  #304 (line in Coconut source)
    "dff",  #305 (line in Coconut source)
    "dff_",  #306 (line in Coconut source)
    "udfs",  #307 (line in Coconut source)
    "udfs_",  #308 (line in Coconut source)
    "udffWith",  #309 (line in Coconut source)
    "udffWith_",  #310 (line in Coconut source)
    "udff",  #311 (line in Coconut source)
    "udff_",  #312 (line in Coconut source)
    "rdfs",  #313 (line in Coconut source)
    "rdfs_",  #314 (line in Coconut source)
    "rdffWith",  #315 (line in Coconut source)
    "rdffWith_",  #316 (line in Coconut source)
    "rdff",  #317 (line in Coconut source)
    "rdff_",  #318 (line in Coconut source)
    "topsort",  #319 (line in Coconut source)
    "topsort_",  #320 (line in Coconut source)
    "scc",  #321 (line in Coconut source)
    "reachable",  #322 (line in Coconut source)
    "components",  #323 (line in Coconut source)
    "noComponents",  #324 (line in Coconut source)
    "isConnected",  #325 (line in Coconut source)
    "condensation"]  #326 (line in Coconut source)
