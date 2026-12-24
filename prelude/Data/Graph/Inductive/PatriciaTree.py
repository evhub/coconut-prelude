#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa38be6f3

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Data/Graph/Inductive/PatriciaTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.Inductive.PatriciaTree: the representation of inductive graphs, a
map from each node to its label and its edges in both directions.

The maps are persistent trees (see prelude.base.inttree), so taking a node out
of a graph or putting one in takes time that's proportional to its number of
edges, times the logarithm of the size of the graph, and leaves the old graph
as it was.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base import inttree as _tree  #13 (line in Coconut source)
from prelude.base.show import showParen  #14 (line in Coconut source)
from prelude.base.show import showString  #14 (line in Coconut source)
from prelude.base.show import showsPrec  #14 (line in Coconut source)
from prelude.base.show import ShowS  #14 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.util import readable_function  #16 (line in Coconut source)


Node = int  #19 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #20 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    LNode = _coconut.TypeAliasType("LNode", '(_coconut.typing.Tuple[int, _coconut_typevar_A_0])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    LNode = _coconut_type_alias('LNode', '(_coconut.typing.Tuple[int, _coconut_typevar_A_0])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #20 (line in Coconut source)

_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #21 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    LEdge = _coconut.TypeAliasType("LEdge", '(_coconut.typing.Tuple[int, int, _coconut_typevar_B_0])', type_params=(_coconut_typevar_B_0,))  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    LEdge = _coconut_type_alias('LEdge', '(_coconut.typing.Tuple[int, int, _coconut_typevar_B_0])', _coconut.globals(), None, None, (_coconut_typevar_B_0,))  #21 (line in Coconut source)

_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    Adj = _coconut.TypeAliasType("Adj", 'T.List[(_coconut.typing.Tuple[_coconut_typevar_B_1, int])]', type_params=(_coconut_typevar_B_1,))  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Adj = _coconut_type_alias('Adj', 'T.List[(_coconut.typing.Tuple[_coconut_typevar_B_1, int])]', _coconut.globals(), None, None, (_coconut_typevar_B_1,))  #22 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #23 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    Context = _coconut.TypeAliasType("Context", '(_coconut.typing.Tuple[Adj[_coconut_typevar_B_2], int, _coconut_typevar_A_1, Adj[_coconut_typevar_B_2]])', type_params=(_coconut_typevar_A_1, _coconut_typevar_B_2,))  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Context = _coconut_type_alias('Context', '(_coconut.typing.Tuple[Adj[_coconut_typevar_B_2], int, _coconut_typevar_A_1, Adj[_coconut_typevar_B_2]])', _coconut.globals(), None, None, (_coconut_typevar_A_1, _coconut_typevar_B_2,))  #23 (line in Coconut source)


#: a node's predecessors, label, and successors, where the first and last are
#:  trees from nodes to the labels of the edges between them, latest first
if TYPE_CHECKING:  #27 (line in Coconut source)
    _Entry = _coconut.TypeAliasType("_Entry", '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _Entry = _coconut_type_alias('_Entry', '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])', _coconut.globals())  #27 (line in Coconut source)



# (type checkers take what a data type iterates over from its fields' types)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #74 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #74 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #78 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields_Gr(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_3]):  #32 (line in Coconut source)
        __match_args__ = ('tree',)  #32 (line in Coconut source)
        def __new__(cls, tree: 'T.Any') -> 'Gr[_coconut.typing.Any, _coconut.typing.Any]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def tree(self) -> 'T.Any':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_Gr(_coconut.typing.NamedTuple("Gr", [("tree", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_3]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
@derive_data_methods  #31 (line in Coconut source)
class Gr(_coconut_data_fields_Gr[_coconut_typevar_A_2, _coconut_typevar_B_3], _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_3]):  #32 (line in Coconut source)
    """
    data Gr a b
    -- a directed graph with labels of type a on its nodes, which are ints,
    --  and of type b on its edges. It's a Functor in the latter, and a
    --  Bifunctor.
    """  #38 (line in Coconut source)

# (in Python, it's like a dict from its nodes to their labels)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('tree',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        tree: T.Any  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tree,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __iter__(self) -> T.Iterator[int]:  #41 (line in Coconut source)
        return iter([v for v, _ in _tree.items(self.tree)])  #41 (line in Coconut source)


    def __len__(self) -> int:  #43 (line in Coconut source)
        return len(_tree.items(self.tree))  #43 (line in Coconut source)


    def __bool__(self) -> bool:  #45 (line in Coconut source)
        return self.tree is not None  #45 (line in Coconut source)


    def __getitem__(self, v: T.Any) -> T.Any:  #47 (line in Coconut source)
        entry = _tree.lookup(v, self.tree)  #48 (line in Coconut source)
        if entry is None:  #49 (line in Coconut source)
            raise KeyError(v)  #50 (line in Coconut source)
        return entry[1]  #51 (line in Coconut source)


    def __contains__(self, v: T.Any) -> bool:  #53 (line in Coconut source)
        return _tree.lookup(v, self.tree) is not None  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #55 (line in Coconut source)
        if TYPE_CHECKING:  #56 (line in Coconut source)
            return (isinstance)(other, Gr) and (self.tree is other.tree or _same_entries(self, other))  #56 (line in Coconut source)
        else:  #56 (line in Coconut source)
            _coconut_tail_operand_0 = (isinstance)(other, Gr)  #56 (line in Coconut source)
            if not _coconut_tail_operand_0:  #56 (line in Coconut source)
                return _coconut_tail_operand_0  #56 (line in Coconut source)
            if self.tree is other.tree:  #56 (line in Coconut source)
                return True  #56 (line in Coconut source)
            return _coconut_tail_call_of(_same_entries)(self, other)  #56 (line in Coconut source)



    def __ne__(self, other: T.Any) -> bool:  #58 (line in Coconut source)
        return not self == other  #58 (line in Coconut source)


    def __hash__(self) -> int:  #60 (line in Coconut source)
        return hash((*_lab_nodes(self), *((v, w) for v, w, _ in _lab_edges(self))))  #60 (line in Coconut source)


    def __repr__(self) -> str:  #62 (line in Coconut source)
        return f"mkGraph({_lab_nodes(self)!r}, {_lab_edges(self)!r})"  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #64 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #65 (line in Coconut source)
            d > 10,  #66 (line in Coconut source)
            _coconut_base_compose(showsPrec(  #67 (line in Coconut source)
                11, _lab_edges(self)),  #68 (line in Coconut source)
            (showString(" "), 0, False), (showsPrec(11, _lab_nodes(self)), 0, False), (showString("mkGraph "), 0, False)))  #67 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_C_0]) -> Gr[_coconut_typevar_A_2, _coconut_typevar_C_0]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(self.__bimap__)(ident, func)  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __bimap__(self, f: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_C_1], g: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_D_0]) -> Gr[_coconut_typevar_C_1, _coconut_typevar_D_0]:  #74 (line in Coconut source)
        _coconut_where_relabel_0 = _coconut_lambda_partial(_tree.mapWithKey, lambda _, ls: tuple(map(g, ls)))  #76 (line in Coconut source)

        return _coconut_tail_call_of(Gr)(_tree.mapWithKey(lambda _, entry: (_coconut_where_relabel_0(entry[0]), f(entry[1]), _coconut_where_relabel_0(entry[2])), self.tree))  #75 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __rand__(self, context: Context[_coconut_typevar_C_2, _coconut_typevar_D_1]) -> Gr[_coconut.typing.Union[_coconut_typevar_A_2, _coconut_typevar_C_2], _coconut.typing.Union[_coconut_typevar_B_3, _coconut_typevar_D_1]]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(_merge)(context, self)  #78 (line in Coconut source)


#: type UGr = Gr () ()

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tree',))  #78 (line in Coconut source)

if TYPE_CHECKING:  #82 (line in Coconut source)
    UGr = _coconut.TypeAliasType("UGr", 'Gr[Unit, Unit]')  # type: _coconut.typing.TypeAlias  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    UGr = _coconut_type_alias('UGr', 'Gr[Unit, Unit]', _coconut.globals())  #82 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #85 (line in Coconut source)

def _lab_nodes(g: Gr[_coconut_typevar_A_3, T.Any]) -> T.List[LNode[_coconut_typevar_A_3]]:  #85 (line in Coconut source)
    return [(v, l) for v, (_, l, _) in _tree.items(g.tree)]  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lab_nodes)  #85 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #88 (line in Coconut source)

def _lab_edges(g: Gr[T.Any, _coconut_typevar_B_4]) -> T.List[LEdge[_coconut_typevar_B_4]]:  #88 (line in Coconut source)
    return [(v, w, l) for v, (_, _, ss) in _tree.items(g.tree) for w, ls in _tree.items(ss) for l in ls]  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lab_edges)  #88 (line in Coconut source)


def _is_permutation(xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Sequence[T.Any]) -> bool:  #93 (line in Coconut source)
    return len(xs) == len(ys) and (xs == ys or all((xs.count(x) == ys.count(x) for x in xs)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_permutation)  #93 (line in Coconut source)


def _same_entries(g: Gr, h: Gr) -> bool:  #97 (line in Coconut source)
    _coconut_where_es_0 = _grouped_edges(g)  #101 (line in Coconut source)
    _coconut_where_fs_0 = _grouped_edges(h)  #102 (line in Coconut source)


    return _lab_nodes(g) == _lab_nodes(h) and len(_coconut_where_es_0) == len(_coconut_where_fs_0) and all(  #98 (line in Coconut source)
        ((v, w) == (x, y) and _is_permutation(ls, ms) for (v, w, ls), (x, y, ms) in zip(_coconut_where_es_0, _coconut_where_fs_0)))  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_entries)  #97 (line in Coconut source)


def _grouped_edges(g: Gr) -> T.List[(_coconut.typing.Tuple[int, int, T.Tuple[T.Any, ...]])]:  #105 (line in Coconut source)
    return [(v, w, ls) for v, (_, _, ss) in _tree.items(g.tree) for w, ls in _tree.items(ss)]  #106 (line in Coconut source)


# Taking graphs apart and putting them together:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped_edges)  #105 (line in Coconut source)


def _adj(edges: _tree.Tree) -> Adj[T.Any]:  #113 (line in Coconut source)
    return [(l, v) for v, ls in _tree.items(edges) for l in ls]  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_adj)  #113 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def _with_label(v: int, l: T.Any, edges: _tree.Tree) -> _tree.Tree:  #116 (line in Coconut source)
    return _coconut_tail_call_of(_tree.insert)(  #116 (line in Coconut source)
        v, (l, *_tree.lookup(v, edges, ())), edges)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_label)  #116 (line in Coconut source)


def _edges_from(adj: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, int])]) -> _tree.Tree:  #121 (line in Coconut source)
    return reduce(lambda edges, lv: _with_label(lv[1], lv[0], edges), adj, None)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edges_from)  #121 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _drop_pred(v: int, tree: _tree.Tree, w: int) -> _tree.Tree:  #124 (line in Coconut source)
    if TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((_tree.delete(v, ps), l, ss)) for [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #125 (line in Coconut source)
    else:  #125 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #125 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
            _coconut_match_check_0 = False  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut_sentinel  #125 (line in Coconut source)
                ps = _coconut_sentinel  #125 (line in Coconut source)
                l = _coconut_sentinel  #125 (line in Coconut source)
                ss = _coconut_sentinel  #125 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #125 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 3):  #125 (line in Coconut source)
                    _coconut_match_set_name_ps = _coconut_match_temp_0[0]  #125 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_0[1]  #125 (line in Coconut source)
                    _coconut_match_set_name_ss = _coconut_match_temp_0[2]  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #125 (line in Coconut source)
                l = _coconut_match_set_name_l  #125 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #125 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #125 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_tree.adjust(w, (def ((ps, l, ss)) => (_tree.delete(v, ps), l, ss)), tree)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)
            if _coconut_match_check_0 is False:  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('_tree.adjust(w, (def ((ps, l, ss)) => (_tree.delete(v, ps), l, ss)), tree)', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            return (_tree.delete(v, ps), l, ss)  #125 (line in Coconut source)

    return _coconut_tail_call_of(_tree.adjust)(w, (((lambda _coconut_lambda_arg_0: ([((_tree.delete(v, ps), l, ss)) for [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), tree)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drop_pred)  #124 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _drop_succ(v: int, tree: _tree.Tree, w: int) -> _tree.Tree:  #128 (line in Coconut source)
    if TYPE_CHECKING:  #129 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((ps, l, _tree.delete(v, ss))) for [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #129 (line in Coconut source)
    else:  #129 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #129 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
            _coconut_match_check_1 = False  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_sentinel  #129 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #129 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut_sentinel  #129 (line in Coconut source)
                ps = _coconut_sentinel  #129 (line in Coconut source)
                l = _coconut_sentinel  #129 (line in Coconut source)
                ss = _coconut_sentinel  #129 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #129 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3):  #129 (line in Coconut source)
                    _coconut_match_set_name_ps = _coconut_match_temp_1[0]  #129 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_1[1]  #129 (line in Coconut source)
                    _coconut_match_set_name_ss = _coconut_match_temp_1[2]  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #129 (line in Coconut source)
                l = _coconut_match_set_name_l  #129 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #129 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #129 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_tree.adjust(w, (def ((ps, l, ss)) => (ps, l, _tree.delete(v, ss))), tree)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)
            if _coconut_match_check_1 is False:  #129 (line in Coconut source)
                raise _coconut_FunctionMatchError('_tree.adjust(w, (def ((ps, l, ss)) => (ps, l, _tree.delete(v, ss))), tree)', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)
            return (ps, l, _tree.delete(v, ss))  #129 (line in Coconut source)

    return _coconut_tail_call_of(_tree.adjust)(w, (((lambda _coconut_lambda_arg_0: ([((ps, l, _tree.delete(v, ss))) for [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), tree)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drop_succ)  #128 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #132 (line in Coconut source)

def _match(v: int, g: Gr[_coconut_typevar_A_4, _coconut_typevar_B_5]) -> (_coconut.typing.Tuple[Maybe[Context[_coconut_typevar_A_4, _coconut_typevar_B_5]], Gr[_coconut_typevar_A_4, _coconut_typevar_B_5]]):  #132 (line in Coconut source)
    entry = _tree.lookup(v, g.tree)  #133 (line in Coconut source)
    if entry is None:  #134 (line in Coconut source)
        return (nothing, g)  #135 (line in Coconut source)
    ps, l, ss = entry  #136 (line in Coconut source)
# (a loop is only in the successors)
    preds = _tree.items(_tree.delete(v, ps))  #138 (line in Coconut source)
    succs = _tree.items(_tree.delete(v, ss))  #139 (line in Coconut source)
    without = reduce(_coconut_partial(_drop_pred, v), map(_coconut.operator.itemgetter((0)), succs), _tree.delete(v, g.tree))  #140 (line in Coconut source)
    return (  #141 (line in Coconut source)
        Just(([(b, w) for w, bs in preds for b in bs], v, l, _adj(ss))),  #142 (line in Coconut source)
        Gr(reduce(_coconut_partial(_drop_succ, v), map(_coconut.operator.itemgetter((0)), preds), without)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_match)  #132 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _add_pred(v: int, tree: _tree.Tree, w: int, ls: T.Tuple[T.Any, ...]) -> _tree.Tree:  #147 (line in Coconut source)
    if TYPE_CHECKING:  #148 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((_tree.insert(v, ls + _tree.lookup(v, ps, ()), ps), l, ss)) for [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #148 (line in Coconut source)
    else:  #148 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #148 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
            _coconut_match_check_2 = False  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_sentinel  #148 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #148 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut_sentinel  #148 (line in Coconut source)
                ps = _coconut_sentinel  #148 (line in Coconut source)
                l = _coconut_sentinel  #148 (line in Coconut source)
                ss = _coconut_sentinel  #148 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
            if _coconut_match_args_len == 1:  #148 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #148 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 3):  #148 (line in Coconut source)
                    _coconut_match_set_name_ps = _coconut_match_temp_2[0]  #148 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_2[1]  #148 (line in Coconut source)
                    _coconut_match_set_name_ss = _coconut_match_temp_2[2]  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_2 = True  #148 (line in Coconut source)
            if _coconut_match_check_2:  #148 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #148 (line in Coconut source)
                l = _coconut_match_set_name_l  #148 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #148 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #148 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_tree.adjust(w, (def ((ps, l, ss)) => (_tree.insert(v, ls + _tree.lookup(v, ps, ()), ps), l, ss)), tree)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #148 (line in Coconut source)
            if _coconut_match_check_2 is False:  #148 (line in Coconut source)
                raise _coconut_FunctionMatchError('_tree.adjust(w, (def ((ps, l, ss)) => (_tree.insert(v, ls + _tree.lookup(v, ps, ()), ps), l, ss)), tree)', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)
            return (_tree.insert(v, ls + _tree.lookup(v, ps, ()), ps), l, ss)  #148 (line in Coconut source)

    return _coconut_tail_call_of(_tree.adjust)(w, (((lambda _coconut_lambda_arg_0: ([((_tree.insert(v, ls + _tree.lookup(v, ps, ()), ps), l, ss)) for [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), tree)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_pred)  #147 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _add_succ(v: int, tree: _tree.Tree, w: int, ls: T.Tuple[T.Any, ...]) -> _tree.Tree:  #151 (line in Coconut source)
    if TYPE_CHECKING:  #152 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((ps, l, _tree.insert(v, ls + _tree.lookup(v, ss, ()), ss))) for [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #152 (line in Coconut source)
    else:  #152 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #152 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
            _coconut_match_check_3 = False  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_sentinel  #152 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #152 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut_sentinel  #152 (line in Coconut source)
                ps = _coconut_sentinel  #152 (line in Coconut source)
                l = _coconut_sentinel  #152 (line in Coconut source)
                ss = _coconut_sentinel  #152 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
            if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #152 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 3):  #152 (line in Coconut source)
                    _coconut_match_set_name_ps = _coconut_match_temp_3[0]  #152 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_3[1]  #152 (line in Coconut source)
                    _coconut_match_set_name_ss = _coconut_match_temp_3[2]  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_3 = True  #152 (line in Coconut source)
            if _coconut_match_check_3:  #152 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #152 (line in Coconut source)
                l = _coconut_match_set_name_l  #152 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #152 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #152 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_tree.adjust(w, (def ((ps, l, ss)) => (ps, l, _tree.insert(v, ls + _tree.lookup(v, ss, ()), ss))), tree)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)
            if _coconut_match_check_3 is False:  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('_tree.adjust(w, (def ((ps, l, ss)) => (ps, l, _tree.insert(v, ls + _tree.lookup(v, ss, ()), ss))), tree)', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
            return (ps, l, _tree.insert(v, ls + _tree.lookup(v, ss, ()), ss))  #152 (line in Coconut source)

    return _coconut_tail_call_of(_tree.adjust)(w, (((lambda _coconut_lambda_arg_0: ([((ps, l, _tree.insert(v, ls + _tree.lookup(v, ss, ()), ss))) for [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), tree)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_succ)  #151 (line in Coconut source)


def _check_node(name: str, tree: _tree.Tree, v: int) -> None:  #155 (line in Coconut source)
    if _tree.lookup(v, tree) is None:  #156 (line in Coconut source)
        error(f"{name}: there's no node {v}")  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_node)  #155 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _merge(context: Context[T.Any, T.Any], g: Gr) -> Gr:  #160 (line in Coconut source)
    ps, v, l, ss = context  #161 (line in Coconut source)
    if v in g:  #162 (line in Coconut source)
        error(f"insert: node {v} is already in the graph")  #163 (line in Coconut source)
    tree = _tree.insert(v, (None, l, None), g.tree)  #164 (line in Coconut source)
    consume((_check_node("insert", tree, w) for _, w in (*ps, *ss)))  #165 (line in Coconut source)
# (reversed, since labels are latest first)
    preds, succs = _edges_from(ps[::-1]), _edges_from(ss[::-1])  #167 (line in Coconut source)
    with_own = _tree.adjust(v, const((preds, l, succs)), tree)  #168 (line in Coconut source)
    with_preds = reduce(lambda t, wls: _add_succ(v, t, *wls), _tree.items(preds), with_own)  #169 (line in Coconut source)
    return _coconut_tail_call_of(Gr)(reduce(lambda t, wls: _add_pred(v, t, *wls), _tree.items(succs), with_preds))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #160 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _ins_node(node: LNode[T.Any], g: Gr) -> Gr:  #173 (line in Coconut source)
    v, l = node  #174 (line in Coconut source)
    entry = _tree.lookup(v, g.tree, (None, None, None))  #175 (line in Coconut source)
    return _coconut_tail_call_of(Gr)(_tree.insert(v, (entry[0], l, entry[2]), g.tree))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ins_node)  #173 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _ins_edge(edge: LEdge[T.Any], g: Gr) -> Gr:  #179 (line in Coconut source)
    v, w, l = edge  #180 (line in Coconut source)
    consume((_check_node("insEdge", g.tree, u) for u in (v, w)))  #181 (line in Coconut source)
    if TYPE_CHECKING:  #182 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((ps, a, _with_label(w, l, ss))) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #182 (line in Coconut source)
    else:  #182 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #182 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)
            _coconut_match_check_4 = False  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_sentinel  #182 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #182 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut_sentinel  #182 (line in Coconut source)
                ps = _coconut_sentinel  #182 (line in Coconut source)
                a = _coconut_sentinel  #182 (line in Coconut source)
                ss = _coconut_sentinel  #182 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
            if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #182 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 3):  #182 (line in Coconut source)
                    _coconut_match_set_name_ps = _coconut_match_temp_4[0]  #182 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_4[1]  #182 (line in Coconut source)
                    _coconut_match_set_name_ss = _coconut_match_temp_4[2]  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_4 = True  #182 (line in Coconut source)
            if _coconut_match_check_4:  #182 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #182 (line in Coconut source)
                a = _coconut_match_set_name_a  #182 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #182 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #182 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'from_v = _tree.adjust(v, (def ((ps, a, ss)) => (ps, a, _with_label(w, l, ss))), g.tree)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #182 (line in Coconut source)
            if _coconut_match_check_4 is False:  #182 (line in Coconut source)
                raise _coconut_FunctionMatchError('from_v = _tree.adjust(v, (def ((ps, a, ss)) => (ps, a, _with_label(w, l, ss))), g.tree)', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)
            return (ps, a, _with_label(w, l, ss))  #182 (line in Coconut source)

    from_v = _tree.adjust(v, (((lambda _coconut_lambda_arg_0: ([((ps, a, _with_label(w, l, ss))) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), g.tree)  #182 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((_with_label(v, l, ps), a, ss)) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #183 (line in Coconut source)
    else:  #183 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #183 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
            _coconut_match_check_5 = False  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut_sentinel  #183 (line in Coconut source)
                ps = _coconut_sentinel  #183 (line in Coconut source)
                a = _coconut_sentinel  #183 (line in Coconut source)
                ss = _coconut_sentinel  #183 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
            if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #183 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 3):  #183 (line in Coconut source)
                    _coconut_match_set_name_ps = _coconut_match_temp_5[0]  #183 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_5[1]  #183 (line in Coconut source)
                    _coconut_match_set_name_ss = _coconut_match_temp_5[2]  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_5 = True  #183 (line in Coconut source)
            if _coconut_match_check_5:  #183 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #183 (line in Coconut source)
                a = _coconut_match_set_name_a  #183 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #183 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #183 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return Gr(_tree.adjust(w, (def ((ps, a, ss)) => (_with_label(v, l, ps), a, ss)), from_v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #183 (line in Coconut source)
            if _coconut_match_check_5 is False:  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('return Gr(_tree.adjust(w, (def ((ps, a, ss)) => (_with_label(v, l, ps), a, ss)), from_v))', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            return (_with_label(v, l, ps), a, ss)  #183 (line in Coconut source)

    return _coconut_tail_call_of(Gr)(_tree.adjust(w, (((lambda _coconut_lambda_arg_0: ([((_with_label(v, l, ps), a, ss)) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), from_v))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ins_edge)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _del_edges_to(v: int, w: int, keep: _coconut.typing.Callable[[T.Tuple[T.Any, ...]], T.Tuple[T.Any, ...]], g: Gr) -> Gr:  #186 (line in Coconut source)
    """Keep only some of the labels of the edges from v to w."""  #187 (line in Coconut source)
    entry = _tree.lookup(v, g.tree)  #188 (line in Coconut source)
    ls = () if entry is None else _tree.lookup(w, entry[2], ())  #189 (line in Coconut source)
    if not ls:  #190 (line in Coconut source)
        return g  #191 (line in Coconut source)
    kept = keep(ls)  #192 (line in Coconut source)
    change = _coconut_complex_partial(_tree.insert, {1: kept}, 3, ()) if kept else _tree.delete  #193 (line in Coconut source)
    if TYPE_CHECKING:  #194 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([((ps, a, change(w, ss))) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #194 (line in Coconut source)
    else:  #194 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #194 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
            _coconut_match_check_6 = False  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_sentinel  #194 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #194 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut_sentinel  #194 (line in Coconut source)
                ps = _coconut_sentinel  #194 (line in Coconut source)
                a = _coconut_sentinel  #194 (line in Coconut source)
                ss = _coconut_sentinel  #194 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #194 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3):  #194 (line in Coconut source)
                    _coconut_match_set_name_ps = _coconut_match_temp_6[0]  #194 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_6[1]  #194 (line in Coconut source)
                    _coconut_match_set_name_ss = _coconut_match_temp_6[2]  #194 (line in Coconut source)
                    if not _coconut_match_kwargs:  #194 (line in Coconut source)
                        _coconut_match_check_6 = True  #194 (line in Coconut source)
            if _coconut_match_check_6:  #194 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #194 (line in Coconut source)
                a = _coconut_match_set_name_a  #194 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #194 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #194 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'from_v = _tree.adjust(v, (def ((ps, a, ss)) => (ps, a, change(w, ss))), g.tree)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #194 (line in Coconut source)
            if _coconut_match_check_6 is False:  #194 (line in Coconut source)
                raise _coconut_FunctionMatchError('from_v = _tree.adjust(v, (def ((ps, a, ss)) => (ps, a, change(w, ss))), g.tree)', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)
            return (ps, a, change(w, ss))  #194 (line in Coconut source)

    from_v = _tree.adjust(v, (((lambda _coconut_lambda_arg_0: ([((ps, a, change(w, ss))) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)), g.tree)  #194 (line in Coconut source)
    if TYPE_CHECKING:  #195 (line in Coconut source)
        _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([((change(v, ps), a, ss)) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #195 (line in Coconut source)
    else:  #195 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #195 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
            _coconut_match_check_7 = False  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_sentinel  #195 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #195 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut_sentinel  #195 (line in Coconut source)
                ps = _coconut_sentinel  #195 (line in Coconut source)
                a = _coconut_sentinel  #195 (line in Coconut source)
                ss = _coconut_sentinel  #195 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
            if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #195 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 3):  #195 (line in Coconut source)
                    _coconut_match_set_name_ps = _coconut_match_temp_7[0]  #195 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_7[1]  #195 (line in Coconut source)
                    _coconut_match_set_name_ss = _coconut_match_temp_7[2]  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_7 = True  #195 (line in Coconut source)
            if _coconut_match_check_7:  #195 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #195 (line in Coconut source)
                a = _coconut_match_set_name_a  #195 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #195 (line in Coconut source)
            if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #195 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return Gr(_tree.adjust(w, (def ((ps, a, ss)) => (change(v, ps), a, ss)), from_v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)
            if _coconut_match_check_7 is False:  #195 (line in Coconut source)
                raise _coconut_FunctionMatchError('return Gr(_tree.adjust(w, (def ((ps, a, ss)) => (change(v, ps), a, ss)), from_v))', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)
            return (change(v, ps), a, ss)  #195 (line in Coconut source)

    return _coconut_tail_call_of(Gr)(_tree.adjust(w, (((lambda _coconut_lambda_arg_0: ([((change(v, ps), a, ss)) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7)), from_v))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_del_edges_to)  #186 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #198 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def _change_edge(v: int, w: int, pick: _coconut.typing.Callable[[_coconut_typevar_B_6], bool], func: _coconut.typing.Callable[[_coconut_typevar_B_6], _coconut_typevar_B_6], g: Gr[_coconut_typevar_A_5, _coconut_typevar_B_6]) -> Gr[_coconut_typevar_A_5, _coconut_typevar_B_6]:  #198 (line in Coconut source)
    """Change the label of the first edge from v to w whose label satisfies pick."""  #199 (line in Coconut source)

    def change(ls: T.Tuple[_coconut_typevar_B_6, ...]) -> T.Tuple[_coconut_typevar_B_6, ...]:  #201 (line in Coconut source)
        i = next((i for i, l in enumerate(ls) if pick(l)))  #202 (line in Coconut source)
        return (*ls[:i], func(ls[i]), *ls[i + 1:])  #203 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(change, None, lambda: {"T": lambda: T, "_coconut_typevar_B_6": lambda: _coconut_typevar_B_6})  #201 (line in Coconut source)


    if TYPE_CHECKING:  #205 (line in Coconut source)
        _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([((ps, a, _tree.adjust(w, change, ss))) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #205 (line in Coconut source)
    else:  #205 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #205 (line in Coconut source)
        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)
            _coconut_match_check_8 = False  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut_sentinel  #205 (line in Coconut source)
                ps = _coconut_sentinel  #205 (line in Coconut source)
                a = _coconut_sentinel  #205 (line in Coconut source)
                ss = _coconut_sentinel  #205 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
            if _coconut_match_args_len == 1:  #205 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #205 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 3):  #205 (line in Coconut source)
                    _coconut_match_set_name_ps = _coconut_match_temp_8[0]  #205 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_8[1]  #205 (line in Coconut source)
                    _coconut_match_set_name_ss = _coconut_match_temp_8[2]  #205 (line in Coconut source)
                    if not _coconut_match_kwargs:  #205 (line in Coconut source)
                        _coconut_match_check_8 = True  #205 (line in Coconut source)
            if _coconut_match_check_8:  #205 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #205 (line in Coconut source)
                a = _coconut_match_set_name_a  #205 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #205 (line in Coconut source)
            if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #205 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'from_v = _tree.adjust(v, (def ((ps, a, ss)) => (ps, a, _tree.adjust(w, change, ss))), g.tree)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #205 (line in Coconut source)
            if _coconut_match_check_8 is False:  #205 (line in Coconut source)
                raise _coconut_FunctionMatchError('from_v = _tree.adjust(v, (def ((ps, a, ss)) => (ps, a, _tree.adjust(w, change, ss))), g.tree)', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)
            return (ps, a, _tree.adjust(w, change, ss))  #205 (line in Coconut source)

    from_v = _tree.adjust(v, (((lambda _coconut_lambda_arg_0: ([((ps, a, _tree.adjust(w, change, ss))) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8)), g.tree)  #205 (line in Coconut source)
    if TYPE_CHECKING:  #206 (line in Coconut source)
        _coconut_lambda_9 = (lambda _coconut_lambda_arg_0: ([((_tree.adjust(v, change, ps), a, ss)) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #206 (line in Coconut source)
    else:  #206 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #206 (line in Coconut source)
        def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)
            _coconut_match_check_9 = False  #206 (line in Coconut source)
            if TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut_sentinel  #206 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #206 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut_sentinel  #206 (line in Coconut source)
                ps = _coconut_sentinel  #206 (line in Coconut source)
                a = _coconut_sentinel  #206 (line in Coconut source)
                ss = _coconut_sentinel  #206 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
            if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #206 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 3):  #206 (line in Coconut source)
                    _coconut_match_set_name_ps = _coconut_match_temp_9[0]  #206 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_9[1]  #206 (line in Coconut source)
                    _coconut_match_set_name_ss = _coconut_match_temp_9[2]  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_9 = True  #206 (line in Coconut source)
            if _coconut_match_check_9:  #206 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #206 (line in Coconut source)
                a = _coconut_match_set_name_a  #206 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #206 (line in Coconut source)
            if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #206 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return Gr(_tree.adjust(w, (def ((ps, a, ss)) => (_tree.adjust(v, change, ps), a, ss)), from_v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)
            if _coconut_match_check_9 is False:  #206 (line in Coconut source)
                raise _coconut_FunctionMatchError('return Gr(_tree.adjust(w, (def ((ps, a, ss)) => (_tree.adjust(v, change, ps), a, ss)), from_v))', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)
            return (_tree.adjust(v, change, ps), a, ss)  #206 (line in Coconut source)

    return _coconut_tail_call_of(Gr)(_tree.adjust(w, (((lambda _coconut_lambda_arg_0: ([((_tree.adjust(v, change, ps), a, ss)) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9)), from_v))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_edge)  #198 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def mkGraph(ns: _coconut.typing.Iterable[LNode[_coconut_typevar_A_6]], es: _coconut.typing.Iterable[LEdge[_coconut_typevar_B_7]]) -> Gr[_coconut_typevar_A_6, _coconut_typevar_B_7]:  #209 (line in Coconut source)
    """
    mkGraph :: Graph gr => [LNode a] -> [LEdge b] -> gr a b
    -- e.g. mkGraph([(1, "a"), (2, "b")], [(1, 2, "edge")]). It makes the whole
    --  graph at once, which is much faster than adding to one
    """  #214 (line in Coconut source)
    labels = dict(ns)  #215 (line in Coconut source)
    edges = list(es)  #216 (line in Coconut source)
    missing = next((u for v, w, _ in edges for u in (v, w) if u not in labels), None)  #217 (line in Coconut source)
    if missing is not None:  #218 (line in Coconut source)
        error(f"mkGraph: there's no node {missing}")  #219 (line in Coconut source)
    succs = _index_edges(((v, w, l) for v, w, l in reversed(edges)))  #220 (line in Coconut source)
    preds = _index_edges(((w, v, l) for v, w, l in reversed(edges)))  #221 (line in Coconut source)
    return _coconut_tail_call_of(Gr)(_tree.fromDict({v: (preds.get(v), l, succs.get(v)) for v, l in labels.items()}))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkGraph)  #209 (line in Coconut source)


readable_function(mkGraph, 2)  #225 (line in Coconut source)


def _index_edges(es: _coconut.typing.Iterable[LEdge[T.Any]]) -> T.Dict[int, _tree.Tree]:  #228 (line in Coconut source)
    return {v: _tree.fromDict({w: tuple(ls) for w, ls in collectby(_coconut.operator.itemgetter((0)), wls, value_func=_coconut.operator.itemgetter((1))).items()})  #229 (line in Coconut source)
        for v, wls in collectby(_coconut.operator.itemgetter((0)), es, value_func=_coconut.operator.itemgetter((_coconut.slice(1, None)))).items()}  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_edges)  #228 (line in Coconut source)


__all__ = [  #234 (line in Coconut source)
    "UGr",  #235 (line in Coconut source)
    "Node",  #236 (line in Coconut source)
    "Gr",  #237 (line in Coconut source)
    "mkGraph"]  #238 (line in Coconut source)
