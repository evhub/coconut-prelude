#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x892eb01f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Data/Graph/Inductive/Internal/Thread.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.Inductive.Internal.Thread: traversals that match each node of a
graph once.

Written as in Haskell, a traversal threads the graph through its recursion,
with each node it comes to taken out. These do the same with a set of the
nodes that have been taken out, which is faster, and with their own stack of
what's left to do, so they work on graphs of any depth.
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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

from prelude.base import inttree  #13 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import Gr  #15 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import Context  #15 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    _Visit = _coconut.TypeAliasType("_Visit", '_coconut.typing.Callable[[int], _coconut.typing.Optional[Context[T.Any, T.Any]]]')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _Visit = _coconut_type_alias('_Visit', '_coconut.typing.Callable[[int], _coconut.typing.Optional[Context[T.Any, T.Any]]]', _coconut.globals())  #18 (line in Coconut source)



def unvisited(g: Gr[T.Any, T.Any]) -> _Visit:  #21 (line in Coconut source)
    """
    A function that takes a node out of what's left of g, as match does,
    returning its context, or None if it isn't there (or not any more).
    """  #25 (line in Coconut source)
    gone: T.Set[int] = set()  #26 (line in Coconut source)

    def adj(edges: inttree.Tree, own: _coconut.typing.Optional[int]) -> T.List[(_coconut.typing.Tuple[T.Any, int])]:  #28 (line in Coconut source)
        return [  #29 (line in Coconut source)
            (l, w)  #30 (line in Coconut source)
            for w, ls in inttree.items(edges)  #31 (line in Coconut source)
            if w not in gone or w == own  #32 (line in Coconut source)
            for l in ls]  #33 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(adj, None, lambda: {"inttree": lambda: inttree, "_coconut": lambda: _coconut, "int": lambda: int, "T": lambda: T})  #28 (line in Coconut source)


    def visit(v: int) -> _coconut.typing.Optional[Context[T.Any, T.Any]]:  #36 (line in Coconut source)
        entry = None if v in gone else inttree.lookup(v, g.tree)  #37 (line in Coconut source)
        if entry is None:  #38 (line in Coconut source)
            return None  #39 (line in Coconut source)
        gone.add(v)  # NOQA (there's no persistent set to thread through the traversal instead)  #40 (line in Coconut source)
        return (adj(entry[0], None), v, entry[1], adj(entry[2], v))  #41 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(visit, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "Context": lambda: Context, "T": lambda: T})  #36 (line in Coconut source)


    return visit  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unvisited)  #21 (line in Coconut source)


def _cons_to_list(xs: T.Any) -> T.List[T.Any]:  #46 (line in Coconut source)
    """The list of the items of nested pairs (last, (..., (first, None)))."""  #47 (line in Coconut source)
    return list(unfold(ident, xs))[::-1]  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_to_list)  #46 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def depthFirst(  #51 (line in Coconut source)
    direction: _coconut.typing.Callable[[Context[_coconut_typevar_A_0, _coconut_typevar_B_0]], _coconut.typing.Iterable[int]],  #52 (line in Coconut source)
    finish: _coconut.typing.Callable[[Context[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut_typevar_C_0], _coconut_typevar_D_0],  #53 (line in Coconut source)
    level: _coconut.typing.Callable[[_coconut.typing.Sequence[Maybe[_coconut_typevar_D_0]]], _coconut_typevar_C_0],  #54 (line in Coconut source)
    vs: _coconut.typing.Iterable[int],  #55 (line in Coconut source)
    g: Gr[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> _coconut_typevar_C_0:  #56 (line in Coconut source)
    """
    Visit vs and what they lead to, depth first: direction gives the nodes to
    go to from a context, finish combines a context with the result for those,
    and level combines the results for a list of nodes (Nothing for each that
    was visited before).
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(_depth_first)(unvisited(g), direction, finish, level, iter(vs), None, ())  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(depthFirst)  #51 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _depth_first(  #67 (line in Coconut source)
    visit: _Visit,  #68 (line in Coconut source)
    direction: T.Any,  #69 (line in Coconut source)
    finish: T.Any,  #70 (line in Coconut source)
    level: T.Any,  #71 (line in Coconut source)
    todo: T.Iterator[int],  #72 (line in Coconut source)
    done: T.Any,  #73 (line in Coconut source)
    stack: T.Any  #74 (line in Coconut source)
    ) -> T.Any:  #75 (line in Coconut source)
    while True:  #67 (line in Coconut source)
        v = next(todo, None)  #76 (line in Coconut source)
        if v is None:  #77 (line in Coconut source)
            results = level(_cons_to_list(done))  #78 (line in Coconut source)
            if not stack:  #79 (line in Coconut source)
                return results  #80 (line in Coconut source)
            (c, siblings, before), outer = stack  #81 (line in Coconut source)
            try:  #82 (line in Coconut source)
                _coconut_tre_check_0 = _depth_first is _coconut_recursive_func_0  #82 (line in Coconut source)
            except _coconut.NameError:  #82 (line in Coconut source)
                _coconut_tre_check_0 = False  #82 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #82 (line in Coconut source)
                (visit, direction, finish, level, todo, done, stack,) = (  #82 (line in Coconut source)
                    visit,  #83 (line in Coconut source)
                    direction,  #84 (line in Coconut source)
                    finish,  #85 (line in Coconut source)
                    level,  #86 (line in Coconut source)
                    siblings,  #87 (line in Coconut source)
                    (Just(finish(c, results)), before),  #88 (line in Coconut source)
                    outer,)  #89 (line in Coconut source)
                continue  #82 (line in Coconut source)
            else:  #82 (line in Coconut source)
                return _coconut_tail_call_of(_depth_first)(  #82 (line in Coconut source)
                    visit,  #83 (line in Coconut source)
                    direction,  #84 (line in Coconut source)
                    finish,  #85 (line in Coconut source)
                    level,  #86 (line in Coconut source)
                    siblings,  #87 (line in Coconut source)
                    (Just(finish(c, results)), before),  #88 (line in Coconut source)
                    outer)  #89 (line in Coconut source)

        context = visit(v)  #91 (line in Coconut source)
        if context is None:  #94 (line in Coconut source)
            try:  #93 (line in Coconut source)
                _coconut_tre_check_0 = _depth_first is _coconut_recursive_func_0  #93 (line in Coconut source)
            except _coconut.NameError:  #93 (line in Coconut source)
                _coconut_tre_check_0 = False  #93 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #93 (line in Coconut source)
                (visit, direction, finish, level, todo, done, stack,) = (visit, direction, finish, level, todo, (nothing, done), stack,)  #93 (line in Coconut source)
                continue  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                return _coconut_tail_call_of(_depth_first)(visit, direction, finish, level, todo, (nothing, done), stack)  #93 (line in Coconut source)
        try:  #95 (line in Coconut source)
            _coconut_tre_check_0 = _depth_first is _coconut_recursive_func_0  #95 (line in Coconut source)
        except _coconut.NameError:  #95 (line in Coconut source)
            _coconut_tre_check_0 = False  #95 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #95 (line in Coconut source)
            (visit, direction, finish, level, todo, done, stack,) = (  #95 (line in Coconut source)
                    visit,  #96 (line in Coconut source)
                    direction,  #97 (line in Coconut source)
                    finish,  #98 (line in Coconut source)
                    level,  #99 (line in Coconut source)
                    iter(direction(context)),  #100 (line in Coconut source)
                    None,  #101 (line in Coconut source)
                    ((context, todo, done), stack),)  #102 (line in Coconut source)
            continue  #95 (line in Coconut source)
        else:  #95 (line in Coconut source)
            return _coconut_tail_call_of(_depth_first)(  #95 (line in Coconut source)
                    visit,  #96 (line in Coconut source)
                    direction,  #97 (line in Coconut source)
                    finish,  #98 (line in Coconut source)
                    level,  #99 (line in Coconut source)
                    iter(direction(context)),  #100 (line in Coconut source)
                    None,  #101 (line in Coconut source)
                    ((context, todo, done), stack))  #102 (line in Coconut source)
        return None  #67 (line in Coconut source)


_coconut_recursive_func_0 = _depth_first  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_depth_first)  #67 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #107 (line in Coconut source)

def breadthFirst(  #107 (line in Coconut source)
    node: _coconut.typing.Callable[[_coconut_typevar_S_0], int],  #108 (line in Coconut source)
    following: _coconut.typing.Callable[[_coconut_typevar_S_0, Context[_coconut_typevar_A_1, _coconut_typevar_B_1]], _coconut.typing.Iterable[_coconut_typevar_S_0]],  #109 (line in Coconut source)
    starts: _coconut.typing.Iterable[_coconut_typevar_S_0],  #110 (line in Coconut source)
    g: Gr[_coconut_typevar_A_1, _coconut_typevar_B_1]  #111 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_S_0, Context[_coconut_typevar_A_1, _coconut_typevar_B_1]])]:  #112 (line in Coconut source)
    """
    Visit nodes in order of how far they are from the starting ones, where a
    step (an S) is a way to get to a node: node gives the node it leads to,
    and following the steps after it. The result has the first step to each
    node, with its context.
    """  #118 (line in Coconut source)
    _coconut_where_visit_0 = unvisited(g)  #129 (line in Coconut source)
    _coconut_where_to_list_0 = lambda c: [] if c is None else [c,]  #130 (line in Coconut source)


    return (list)((flatten)((takewhile)(bool, iterate(  #119 (line in Coconut source)
        # (forced, since visiting has to happen in order)
        lambda layer: [  #121 (line in Coconut source)
            (s, c)  #122 (line in Coconut source)
            for step, before in layer  #123 (line in Coconut source)
            for s in following(step, before)  #124 (line in Coconut source)
            for c in _coconut_where_to_list_0(_coconut_where_visit_0(node(s)))],  #125 (line in Coconut source)
        [(s, c) for s in starts for c in _coconut_where_to_list_0(_coconut_where_visit_0(node(s)))]))))  #127 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(breadthFirst)  #107 (line in Coconut source)


__all__ = [  #133 (line in Coconut source)
    "unvisited",  #134 (line in Coconut source)
    "depthFirst",  #135 (line in Coconut source)
    "breadthFirst"]  #136 (line in Coconut source)
