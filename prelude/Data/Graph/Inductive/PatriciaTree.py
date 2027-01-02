#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbb192c36

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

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
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #74 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #85 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_items_Gr(_coconut.typing.Tuple['int', ...]):  #32 (line in Coconut source)
        pass  #32 (line in Coconut source)
    class _coconut_data_fields_Gr(_coconut.data_own.contains, _coconut.data_own.getitem, _coconut_data_items_Gr, _coconut.data_fields_of[_coconut.typing.Tuple['T.Any']], _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_3]):  #32 (line in Coconut source)
        __match_args__ = ('tree',)  #32 (line in Coconut source)
        def __new__(cls, tree: 'T.Any') -> 'Gr[_coconut.typing.Any, _coconut.typing.Any]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def tree(self) -> 'T.Any':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_Gr(_coconut.NamedTuple("Gr", [("tree", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_3]):  #32 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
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
        return hash(  #60 (line in Coconut source)
            (*_lab_nodes(self), *((v, w) for v, w, _ in _lab_edges(self))))  #61 (line in Coconut source)


    def __repr__(self) -> str:  #64 (line in Coconut source)
        return f"mkGraph({_lab_nodes(self)!r}, {_lab_edges(self)!r})"  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #66 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #67 (line in Coconut source)
            d > 10,  #68 (line in Coconut source)
            _coconut_base_compose(showsPrec(  #69 (line in Coconut source)
                11, _lab_edges(self)),  #70 (line in Coconut source)
            (showString(" "), 0, False), (showsPrec(11, _lab_nodes(self)), 0, False), (showString("mkGraph "), 0, False)))  #69 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_C_0]) -> Gr[_coconut_typevar_A_2, _coconut_typevar_C_0]:  #74 (line in Coconut source)
        return _coconut_tail_call_of(self.__bimap__)(ident, func)  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __bimap__(self, f: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_C_1], g: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_D_0]) -> Gr[_coconut_typevar_C_1, _coconut_typevar_D_0]:  #76 (line in Coconut source)
        _coconut_where_relabel_0 = _coconut_lambda_partial(_tree.mapWithKey, lambda _, ls: tuple(map(g, ls)))  #83 (line in Coconut source)

        return _coconut_tail_call_of(Gr)(  #77 (line in Coconut source)
            _tree.mapWithKey(  #78 (line in Coconut source)
                lambda _, entry: (_coconut_where_relabel_0(entry[0]), f(entry[1]), _coconut_where_relabel_0(entry[2])),  #79 (line in Coconut source)
                self.tree))  #80 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def __rand__(  #85 (line in Coconut source)
        self, context: Context[_coconut_typevar_C_2, _coconut_typevar_D_1]) -> Gr[_coconut.Union[_coconut_typevar_A_2, _coconut_typevar_C_2], _coconut.Union[_coconut_typevar_B_3, _coconut_typevar_D_1]]:  #88 (line in Coconut source)
        return _coconut_tail_call_of(_merge)(context, self)  #88 (line in Coconut source)


    #: type UGr = Gr () ()

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tree',))  #85 (line in Coconut source)

if TYPE_CHECKING:  #92 (line in Coconut source)
    UGr = _coconut.TypeAliasType("UGr", 'Gr[Unit, Unit]')  # type: _coconut.typing.TypeAlias  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    UGr = _coconut_type_alias('UGr', 'Gr[Unit, Unit]', _coconut.globals())  #92 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #95 (line in Coconut source)

def _lab_nodes(g: Gr[_coconut_typevar_A_3, T.Any]) -> T.List[LNode[_coconut_typevar_A_3]]:  #95 (line in Coconut source)
    return [(v, l) for v, (_, l, _) in _tree.items(g.tree)]  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lab_nodes)  #95 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #100 (line in Coconut source)

def _lab_edges(g: Gr[T.Any, _coconut_typevar_B_4]) -> T.List[LEdge[_coconut_typevar_B_4]]:  #100 (line in Coconut source)
    return [(v, w, l)  #101 (line in Coconut source)
        for v, (_, _, ss) in _tree.items(g.tree)  #102 (line in Coconut source)
        for w, ls in _tree.items(ss)  #103 (line in Coconut source)
        for l in ls]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lab_edges)  #100 (line in Coconut source)


def _is_permutation(xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Sequence[T.Any]) -> bool:  #108 (line in Coconut source)
    return len(xs) == len(ys) and (xs == ys or all((xs.count(x) == ys.count(x) for x in xs)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_permutation)  #108 (line in Coconut source)


def _same_entries(g: Gr, h: Gr) -> bool:  #112 (line in Coconut source)
    _coconut_where_es_0 = _grouped_edges(g)  #117 (line in Coconut source)
    _coconut_where_fs_0 = _grouped_edges(h)  #118 (line in Coconut source)


    return _lab_nodes(g) == _lab_nodes(h) and len(_coconut_where_es_0) == len(_coconut_where_fs_0) and all(  #113 (line in Coconut source)
        ((v, w) == (x, y) and _is_permutation(ls, ms)  #114 (line in Coconut source)
        for (v, w, ls), (x, y, ms) in zip(_coconut_where_es_0, _coconut_where_fs_0)))  #115 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same_entries)  #112 (line in Coconut source)


def _grouped_edges(g: Gr) -> T.List[(_coconut.typing.Tuple[int, int, T.Tuple[T.Any, ...]])]:  #121 (line in Coconut source)
    return [(v, w, ls) for v, (_, _, ss) in _tree.items(g.tree) for w, ls in _tree.items(ss)]  #122 (line in Coconut source)


# Taking graphs apart and putting them together:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped_edges)  #121 (line in Coconut source)


def _adj(edges: _tree.Tree) -> Adj[T.Any]:  #129 (line in Coconut source)
    return [(l, v) for v, ls in _tree.items(edges) for l in ls]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_adj)  #129 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _with_label(v: int, l: T.Any, edges: _tree.Tree) -> _tree.Tree:  #134 (line in Coconut source)
    return _coconut_tail_call_of(_tree.insert)(  #134 (line in Coconut source)
        v, (l, *_tree.lookup(v, edges, ())), edges)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_label)  #134 (line in Coconut source)


def _edges_from(adj: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, int])]) -> _tree.Tree:  #139 (line in Coconut source)
    return reduce(  #139 (line in Coconut source)
        lambda edges, lv: _with_label(lv[1], lv[0], edges), adj, None)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edges_from)  #139 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _drop_pred(v: int, tree: _tree.Tree, w: int) -> _tree.Tree:  #144 (line in Coconut source)
    if TYPE_CHECKING:  #145 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((_tree.delete(v, ps), l, ss)) for [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #145 (line in Coconut source)
    else:  #145 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #145 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut.unmatched  #145 (line in Coconut source)
                _coconut_match_set_name_l = _coconut.unmatched  #145 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut.unmatched  #145 (line in Coconut source)
                ps = _coconut.unmatched  #145 (line in Coconut source)
                l = _coconut.unmatched  #145 (line in Coconut source)
                ss = _coconut.unmatched  #145 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #145 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, l, ss))', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #145 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #145 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, l, ss))', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)
            _coconut_match_set_name_ps = _coconut_match_temp_0[0]  #145 (line in Coconut source)
            _coconut_match_set_name_l = _coconut_match_temp_0[1]  #145 (line in Coconut source)
            _coconut_match_set_name_ss = _coconut_match_temp_0[2]  #145 (line in Coconut source)
            if _coconut_match_kwargs:  #145 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, l, ss))', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)
            ps = _coconut_match_set_name_ps  #145 (line in Coconut source)
            l = _coconut_match_set_name_l  #145 (line in Coconut source)
            ss = _coconut_match_set_name_ss  #145 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #145 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ps, l, ss))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)
            return (_tree.delete(v, ps), l, ss)  #145 (line in Coconut source)

    return _coconut_tail_call_of(_tree.adjust)(w, (((lambda _coconut_lambda_arg_0: ([((_tree.delete(v, ps), l, ss)) for [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), tree)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drop_pred)  #144 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _drop_succ(v: int, tree: _tree.Tree, w: int) -> _tree.Tree:  #148 (line in Coconut source)
    if TYPE_CHECKING:  #149 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((ps, l, _tree.delete(v, ss))) for [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #149 (line in Coconut source)
    else:  #149 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #149 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut.unmatched  #149 (line in Coconut source)
                _coconut_match_set_name_l = _coconut.unmatched  #149 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut.unmatched  #149 (line in Coconut source)
                ps = _coconut.unmatched  #149 (line in Coconut source)
                l = _coconut.unmatched  #149 (line in Coconut source)
                ss = _coconut.unmatched  #149 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #149 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, l, ss))', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #149 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #149 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, l, ss))', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)
            _coconut_match_set_name_ps = _coconut_match_temp_1[0]  #149 (line in Coconut source)
            _coconut_match_set_name_l = _coconut_match_temp_1[1]  #149 (line in Coconut source)
            _coconut_match_set_name_ss = _coconut_match_temp_1[2]  #149 (line in Coconut source)
            if _coconut_match_kwargs:  #149 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, l, ss))', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)
            ps = _coconut_match_set_name_ps  #149 (line in Coconut source)
            l = _coconut_match_set_name_l  #149 (line in Coconut source)
            ss = _coconut_match_set_name_ss  #149 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #149 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ps, l, ss))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #149 (line in Coconut source)
            return (ps, l, _tree.delete(v, ss))  #149 (line in Coconut source)

    return _coconut_tail_call_of(_tree.adjust)(w, (((lambda _coconut_lambda_arg_0: ([((ps, l, _tree.delete(v, ss))) for [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), tree)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drop_succ)  #148 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #152 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #152 (line in Coconut source)

def _match(v: int, g: Gr[_coconut_typevar_A_4, _coconut_typevar_B_5]) -> (_coconut.typing.Tuple[Maybe[Context[_coconut_typevar_A_4, _coconut_typevar_B_5]], Gr[_coconut_typevar_A_4, _coconut_typevar_B_5]]):  #152 (line in Coconut source)
    entry = _tree.lookup(v, g.tree)  #153 (line in Coconut source)
    if entry is None:  #154 (line in Coconut source)
        return (nothing, g)  #155 (line in Coconut source)
    ps, l, ss = entry  #156 (line in Coconut source)
    # (a loop is only in the successors)
    preds = _tree.items(_tree.delete(v, ps))  #158 (line in Coconut source)
    succs = _tree.items(_tree.delete(v, ss))  #159 (line in Coconut source)
    without = reduce(_coconut_partial(_drop_pred, v), map(_coconut.operator.itemgetter((0)), succs), _tree.delete(v, g.tree))  #160 (line in Coconut source)
    return (  #161 (line in Coconut source)
        Just(([(b, w) for w, bs in preds for b in bs], v, l, _adj(ss))),  #162 (line in Coconut source)
        Gr(reduce(_coconut_partial(_drop_succ, v), map(_coconut.operator.itemgetter((0)), preds), without)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_match)  #152 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _add_pred(v: int, tree: _tree.Tree, w: int, ls: T.Tuple[T.Any, ...]) -> _tree.Tree:  #167 (line in Coconut source)
    if TYPE_CHECKING:  #168 (line in Coconut source)
        _coconut_lambda_2 = (  #172 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #171 (line in Coconut source)
                    _tree.insert(v, ls + _tree.lookup(v, ps, ()), ps), l, ss)) for  #172 (line in Coconut source)
                [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #171 (line in Coconut source)
    else:  #168 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #168 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut.unmatched  #168 (line in Coconut source)
                _coconut_match_set_name_l = _coconut.unmatched  #168 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut.unmatched  #168 (line in Coconut source)
                ps = _coconut.unmatched  #168 (line in Coconut source)
                l = _coconut.unmatched  #168 (line in Coconut source)
                ss = _coconut.unmatched  #168 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #168 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, l, ss))', _coconut_match_args, _coconut_match_kwargs)  #168 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #168 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 3)):  #168 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, l, ss))', _coconut_match_args, _coconut_match_kwargs)  #168 (line in Coconut source)
            _coconut_match_set_name_ps = _coconut_match_temp_2[0]  #168 (line in Coconut source)
            _coconut_match_set_name_l = _coconut_match_temp_2[1]  #168 (line in Coconut source)
            _coconut_match_set_name_ss = _coconut_match_temp_2[2]  #168 (line in Coconut source)
            if _coconut_match_kwargs:  #168 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, l, ss))', _coconut_match_args, _coconut_match_kwargs)  #168 (line in Coconut source)
            ps = _coconut_match_set_name_ps  #168 (line in Coconut source)
            l = _coconut_match_set_name_l  #168 (line in Coconut source)
            ss = _coconut_match_set_name_ss  #168 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #168 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ps, l, ss))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #168 (line in Coconut source)
            return (_tree.insert(v, ls + _tree.lookup(v, ps, ()), ps), l, ss)  #172 (line in Coconut source)

    return _coconut_tail_call_of(_tree.adjust)(  #168 (line in Coconut source)
        w, (  #169 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([((  #171 (line in Coconut source)
                _tree.insert(v, ls + _tree.lookup(v, ps, ()), ps), l, ss)) for  #172 (line in Coconut source)
            [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #171 (line in Coconut source)
        tree)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_pred)  #167 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _add_succ(v: int, tree: _tree.Tree, w: int, ls: T.Tuple[T.Any, ...]) -> _tree.Tree:  #179 (line in Coconut source)
    if TYPE_CHECKING:  #180 (line in Coconut source)
        _coconut_lambda_3 = (  #184 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #183 (line in Coconut source)
                    ps, l, _tree.insert(v, ls + _tree.lookup(v, ss, ()), ss))) for  #184 (line in Coconut source)
                [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #183 (line in Coconut source)
    else:  #180 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #180 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut.unmatched  #180 (line in Coconut source)
                _coconut_match_set_name_l = _coconut.unmatched  #180 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut.unmatched  #180 (line in Coconut source)
                ps = _coconut.unmatched  #180 (line in Coconut source)
                l = _coconut.unmatched  #180 (line in Coconut source)
                ss = _coconut.unmatched  #180 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #180 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, l, ss))', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #180 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 3)):  #180 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, l, ss))', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)
            _coconut_match_set_name_ps = _coconut_match_temp_3[0]  #180 (line in Coconut source)
            _coconut_match_set_name_l = _coconut_match_temp_3[1]  #180 (line in Coconut source)
            _coconut_match_set_name_ss = _coconut_match_temp_3[2]  #180 (line in Coconut source)
            if _coconut_match_kwargs:  #180 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, l, ss))', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)
            ps = _coconut_match_set_name_ps  #180 (line in Coconut source)
            l = _coconut_match_set_name_l  #180 (line in Coconut source)
            ss = _coconut_match_set_name_ss  #180 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #180 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ps, l, ss))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)
            return (ps, l, _tree.insert(v, ls + _tree.lookup(v, ss, ()), ss))  #184 (line in Coconut source)

    return _coconut_tail_call_of(_tree.adjust)(  #180 (line in Coconut source)
        w, (  #181 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([((  #183 (line in Coconut source)
                ps, l, _tree.insert(v, ls + _tree.lookup(v, ss, ()), ss))) for  #184 (line in Coconut source)
            [ps, l, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #183 (line in Coconut source)
        tree)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_succ)  #179 (line in Coconut source)


def _check_node(name: str, tree: _tree.Tree, v: int) -> None:  #191 (line in Coconut source)
    if _tree.lookup(v, tree) is None:  #192 (line in Coconut source)
        error(f"{name}: there's no node {v}")  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_node)  #191 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _merge(context: Context[T.Any, T.Any], g: Gr) -> Gr:  #196 (line in Coconut source)
    ps, v, l, ss = context  #197 (line in Coconut source)
    if v in g:  #198 (line in Coconut source)
        error(f"insert: node {v} is already in the graph")  #199 (line in Coconut source)
    tree = _tree.insert(v, (None, l, None), g.tree)  #200 (line in Coconut source)
    consume((_check_node("insert", tree, w) for _, w in (*ps, *ss)))  #201 (line in Coconut source)
    # (reversed, since labels are latest first)
    preds, succs = _edges_from(ps[::-1]), _edges_from(ss[::-1])  #203 (line in Coconut source)
    with_own = _tree.adjust(v, const((preds, l, succs)), tree)  #204 (line in Coconut source)
    with_preds = reduce(lambda t, wls: _add_succ(v, t, *wls), _tree.items(preds), with_own)  #205 (line in Coconut source)
    return _coconut_tail_call_of(Gr)(reduce(lambda t, wls: _add_pred(v, t, *wls), _tree.items(succs), with_preds))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #196 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _ins_node(node: LNode[T.Any], g: Gr) -> Gr:  #209 (line in Coconut source)
    v, l = node  #210 (line in Coconut source)
    entry = _tree.lookup(v, g.tree, (None, None, None))  #211 (line in Coconut source)
    return _coconut_tail_call_of(Gr)(_tree.insert(v, (entry[0], l, entry[2]), g.tree))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ins_node)  #209 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _ins_edge(edge: LEdge[T.Any], g: Gr) -> Gr:  #215 (line in Coconut source)
    v, w, l = edge  #216 (line in Coconut source)
    consume((_check_node("insEdge", g.tree, u) for u in (v, w)))  #217 (line in Coconut source)
    if TYPE_CHECKING:  #218 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((ps, a, _with_label(w, l, ss))) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #219 (line in Coconut source)
    else:  #218 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #218 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut.unmatched  #218 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #218 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut.unmatched  #218 (line in Coconut source)
                ps = _coconut.unmatched  #219 (line in Coconut source)
                a = _coconut.unmatched  #219 (line in Coconut source)
                ss = _coconut.unmatched  #219 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #218 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #218 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #218 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #218 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #218 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3)):  #218 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #218 (line in Coconut source)
            _coconut_match_set_name_ps = _coconut_match_temp_4[0]  #218 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_4[1]  #218 (line in Coconut source)
            _coconut_match_set_name_ss = _coconut_match_temp_4[2]  #218 (line in Coconut source)
            if _coconut_match_kwargs:  #218 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #218 (line in Coconut source)
            ps = _coconut_match_set_name_ps  #218 (line in Coconut source)
            a = _coconut_match_set_name_a  #218 (line in Coconut source)
            ss = _coconut_match_set_name_ss  #218 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #218 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ps, a, ss))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #218 (line in Coconut source)
            return (ps, a, _with_label(w, l, ss))  #219 (line in Coconut source)

    from_v = _tree.adjust(  #218 (line in Coconut source)
        v, (((lambda _coconut_lambda_arg_0: ([((ps, a, _with_label(w, l, ss))) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), g.tree)  #219 (line in Coconut source)
    if TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((_with_label(v, l, ps), a, ss)) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #222 (line in Coconut source)
    else:  #221 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #221 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut.unmatched  #221 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #221 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut.unmatched  #221 (line in Coconut source)
                ps = _coconut.unmatched  #222 (line in Coconut source)
                a = _coconut.unmatched  #222 (line in Coconut source)
                ss = _coconut.unmatched  #222 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #221 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #221 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 3)):  #221 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)
            _coconut_match_set_name_ps = _coconut_match_temp_5[0]  #221 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_5[1]  #221 (line in Coconut source)
            _coconut_match_set_name_ss = _coconut_match_temp_5[2]  #221 (line in Coconut source)
            if _coconut_match_kwargs:  #221 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)
            ps = _coconut_match_set_name_ps  #221 (line in Coconut source)
            a = _coconut_match_set_name_a  #221 (line in Coconut source)
            ss = _coconut_match_set_name_ss  #221 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #221 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ps, a, ss))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #221 (line in Coconut source)
            return (_with_label(v, l, ps), a, ss)  #222 (line in Coconut source)

    return _coconut_tail_call_of(Gr)(  #221 (line in Coconut source)
        _tree.adjust(w, (((lambda _coconut_lambda_arg_0: ([((_with_label(v, l, ps), a, ss)) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), from_v))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ins_edge)  #215 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _del_edges_to(  #226 (line in Coconut source)
    v: int,  #227 (line in Coconut source)
    w: int,  #228 (line in Coconut source)
    keep: _coconut.typing.Callable[[T.Tuple[T.Any, ...]], T.Tuple[T.Any, ...]],  #229 (line in Coconut source)
    g: Gr  #230 (line in Coconut source)
    ) -> Gr:  #231 (line in Coconut source)
    """Keep only some of the labels of the edges from v to w."""  #232 (line in Coconut source)
    entry = _tree.lookup(v, g.tree)  #233 (line in Coconut source)
    ls = () if entry is None else _tree.lookup(w, entry[2], ())  #234 (line in Coconut source)
    if not ls:  #235 (line in Coconut source)
        return g  #236 (line in Coconut source)
    kept = keep(ls)  #237 (line in Coconut source)
    change = _coconut_complex_partial(_tree.insert, {1: kept}, 3, ()) if kept else _tree.delete  #238 (line in Coconut source)
    if TYPE_CHECKING:  #239 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([((ps, a, change(w, ss))) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #239 (line in Coconut source)
    else:  #239 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #239 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)
            if TYPE_CHECKING:  #239 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut.unmatched  #239 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #239 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut.unmatched  #239 (line in Coconut source)
                ps = _coconut.unmatched  #239 (line in Coconut source)
                a = _coconut.unmatched  #239 (line in Coconut source)
                ss = _coconut.unmatched  #239 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #239 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #239 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 3)):  #239 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)
            _coconut_match_set_name_ps = _coconut_match_temp_6[0]  #239 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_6[1]  #239 (line in Coconut source)
            _coconut_match_set_name_ss = _coconut_match_temp_6[2]  #239 (line in Coconut source)
            if _coconut_match_kwargs:  #239 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)
            ps = _coconut_match_set_name_ps  #239 (line in Coconut source)
            a = _coconut_match_set_name_a  #239 (line in Coconut source)
            ss = _coconut_match_set_name_ss  #239 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #239 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ps, a, ss))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #239 (line in Coconut source)
            return (ps, a, change(w, ss))  #239 (line in Coconut source)

    from_v = _tree.adjust(v, (((lambda _coconut_lambda_arg_0: ([((ps, a, change(w, ss))) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)), g.tree)  #239 (line in Coconut source)
    if TYPE_CHECKING:  #240 (line in Coconut source)
        _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([((change(v, ps), a, ss)) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #240 (line in Coconut source)
    else:  #240 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #240 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut.unmatched  #240 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #240 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut.unmatched  #240 (line in Coconut source)
                ps = _coconut.unmatched  #240 (line in Coconut source)
                a = _coconut.unmatched  #240 (line in Coconut source)
                ss = _coconut.unmatched  #240 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #240 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #240 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 3)):  #240 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)
            _coconut_match_set_name_ps = _coconut_match_temp_7[0]  #240 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_7[1]  #240 (line in Coconut source)
            _coconut_match_set_name_ss = _coconut_match_temp_7[2]  #240 (line in Coconut source)
            if _coconut_match_kwargs:  #240 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)
            ps = _coconut_match_set_name_ps  #240 (line in Coconut source)
            a = _coconut_match_set_name_a  #240 (line in Coconut source)
            ss = _coconut_match_set_name_ss  #240 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #240 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ps, a, ss))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #240 (line in Coconut source)
            return (change(v, ps), a, ss)  #240 (line in Coconut source)

    return _coconut_tail_call_of(Gr)(_tree.adjust(w, (((lambda _coconut_lambda_arg_0: ([((change(v, ps), a, ss)) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7)), from_v))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_del_edges_to)  #226 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def _change_edge(  #243 (line in Coconut source)
    v: int,  #244 (line in Coconut source)
    w: int,  #245 (line in Coconut source)
    pick: _coconut.typing.Callable[[_coconut_typevar_B_6], bool],  #246 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_6], _coconut_typevar_B_6],  #247 (line in Coconut source)
    g: Gr[_coconut_typevar_A_5, _coconut_typevar_B_6]  #248 (line in Coconut source)
    ) -> Gr[_coconut_typevar_A_5, _coconut_typevar_B_6]:  #249 (line in Coconut source)
    """Change the label of the first edge from v to w whose label satisfies pick."""  #250 (line in Coconut source)

    def change(ls: T.Tuple[_coconut_typevar_B_6, ...]) -> T.Tuple[_coconut_typevar_B_6, ...]:  #252 (line in Coconut source)
        i = next((i for i, l in enumerate(ls) if pick(l)))  #253 (line in Coconut source)
        return (*ls[:i], func(ls[i]), *ls[i + 1:])  #254 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(change, None, lambda: {"T": lambda: T, "_coconut_typevar_B_6": lambda: _coconut_typevar_B_6})  #252 (line in Coconut source)


    if TYPE_CHECKING:  #256 (line in Coconut source)
        _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([((ps, a, _tree.adjust(w, change, ss))) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #257 (line in Coconut source)
    else:  #256 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #256 (line in Coconut source)
        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #256 (line in Coconut source)
            if TYPE_CHECKING:  #256 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut.unmatched  #256 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #256 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut.unmatched  #256 (line in Coconut source)
                ps = _coconut.unmatched  #257 (line in Coconut source)
                a = _coconut.unmatched  #257 (line in Coconut source)
                ss = _coconut.unmatched  #257 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #256 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #256 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #256 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #256 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 3)):  #256 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)
            _coconut_match_set_name_ps = _coconut_match_temp_8[0]  #256 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_8[1]  #256 (line in Coconut source)
            _coconut_match_set_name_ss = _coconut_match_temp_8[2]  #256 (line in Coconut source)
            if _coconut_match_kwargs:  #256 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)
            ps = _coconut_match_set_name_ps  #256 (line in Coconut source)
            a = _coconut_match_set_name_a  #256 (line in Coconut source)
            ss = _coconut_match_set_name_ss  #256 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #256 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ps, a, ss))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #256 (line in Coconut source)
            return (ps, a, _tree.adjust(w, change, ss))  #257 (line in Coconut source)

    from_v = _tree.adjust(  #256 (line in Coconut source)
        v, (((lambda _coconut_lambda_arg_0: ([((ps, a, _tree.adjust(w, change, ss))) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8)), g.tree)  #257 (line in Coconut source)
    if TYPE_CHECKING:  #259 (line in Coconut source)
        _coconut_lambda_9 = (lambda _coconut_lambda_arg_0: ([((_tree.adjust(v, change, ps), a, ss)) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #261 (line in Coconut source)
    else:  #259 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #259 (line in Coconut source)
        def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_match_set_name_ps = _coconut.unmatched  #259 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #259 (line in Coconut source)
                _coconut_match_set_name_ss = _coconut.unmatched  #259 (line in Coconut source)
                ps = _coconut.unmatched  #261 (line in Coconut source)
                a = _coconut.unmatched  #261 (line in Coconut source)
                ss = _coconut.unmatched  #261 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #259 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #259 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #259 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 3)):  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            _coconut_match_set_name_ps = _coconut_match_temp_9[0]  #259 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_9[1]  #259 (line in Coconut source)
            _coconut_match_set_name_ss = _coconut_match_temp_9[2]  #259 (line in Coconut source)
            if _coconut_match_kwargs:  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ps, a, ss))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            ps = _coconut_match_set_name_ps  #259 (line in Coconut source)
            a = _coconut_match_set_name_a  #259 (line in Coconut source)
            ss = _coconut_match_set_name_ss  #259 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #259 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ps, a, ss))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #259 (line in Coconut source)
            return (_tree.adjust(v, change, ps), a, ss)  #261 (line in Coconut source)

    return _coconut_tail_call_of(Gr)(  #259 (line in Coconut source)
        _tree.adjust(  #260 (line in Coconut source)
            w, (((lambda _coconut_lambda_arg_0: ([((_tree.adjust(v, change, ps), a, ss)) for [ps, a, ss] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9)), from_v))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_edge)  #243 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #266 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #271 (line in Coconut source)
def mkGraph(ns: _coconut.typing.Iterable[LNode[_coconut_typevar_A_6]], es: _coconut.typing.Iterable[LEdge[_coconut_typevar_B_7]]) -> Gr[_coconut_typevar_A_6, _coconut_typevar_B_7]:  #266 (line in Coconut source)
    """
    mkGraph :: Graph gr => [LNode a] -> [LEdge b] -> gr a b
    -- e.g. mkGraph([(1, "a"), (2, "b")], [(1, 2, "edge")]). It makes the whole
    --  graph at once, which is much faster than adding to one
    """  #271 (line in Coconut source)
    labels = dict(ns)  #272 (line in Coconut source)
    edges = list(es)  #273 (line in Coconut source)
    missing = next((u for v, w, _ in edges for u in (v, w) if u not in labels), None)  #274 (line in Coconut source)
    if missing is not None:  #275 (line in Coconut source)
        error(f"mkGraph: there's no node {missing}")  #276 (line in Coconut source)
    succs = _index_edges(((v, w, l) for v, w, l in reversed(edges)))  #277 (line in Coconut source)
    preds = _index_edges(((w, v, l) for v, w, l in reversed(edges)))  #278 (line in Coconut source)
    return _coconut_tail_call_of(Gr)(  #279 (line in Coconut source)
        _tree.fromDict({v: (preds.get(v), l, succs.get(v)) for v, l in labels.items()}))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkGraph)  #266 (line in Coconut source)


readable_function(mkGraph, 2)  #284 (line in Coconut source)


def _index_edges(es: _coconut.typing.Iterable[LEdge[T.Any]]) -> T.Dict[int, _tree.Tree]:  #287 (line in Coconut source)
    return {v: _tree.fromDict(  #288 (line in Coconut source)
            {w: tuple(ls) for w, ls in collectby(_coconut.operator.itemgetter((0)), wls, value_func=_coconut.operator.itemgetter((1))).items()})  #289 (line in Coconut source)
        for v, wls in collectby(_coconut.operator.itemgetter((0)), es, value_func=_coconut.operator.itemgetter((_coconut.slice(1, None)))).items()}  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_edges)  #287 (line in Coconut source)


__all__ = [  #295 (line in Coconut source)
    "UGr",  #296 (line in Coconut source)
    "Node",  #297 (line in Coconut source)
    "Gr",  #298 (line in Coconut source)
    "mkGraph"]  #299 (line in Coconut source)
