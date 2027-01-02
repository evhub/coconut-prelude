#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x371b8691

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Algorithms/Geometry/EuclideanMST.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.EuclideanMST: the shortest way to connect points by lines between them.

    drawTree(euclideanMST([Point2(0, 0), Point2(1, 1), Point2(5, 0)]) |> fmap$(show))
    # Point2 0 0
    # |
    # `- Point2 1 1
    #    |
    #    `- Point2 5 0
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any


if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.Algorithms.Geometry.DelaunayTriangulation.DivideAndConquer import delaunayTriangulation  #14 (line in Coconut source)
from prelude.Algorithms.Geometry.DelaunayTriangulation.Types import edgesAsVertices  #17 (line in Coconut source)
from prelude.base.inttree import Tree as Inttree  #18 (line in Coconut source)
from prelude.base.inttree import insert  #18 (line in Coconut source)
from prelude.base.inttree import lookup  #18 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #19 (line in Coconut source)
from prelude.Data.Tree import Tree  #20 (line in Coconut source)
from prelude.Data.Tree import unfoldTree  #20 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #23 (line in Coconut source)

@_coconut_tco  #27 (line in Coconut source)
def euclideanMST(points: _coconut.typing.Iterable[_coconut_typevar_P_0]) -> Tree[_coconut_typevar_P_0]:  #23 (line in Coconut source)
    """
    euclideanMST :: (Ord r, Fractional r) => NonEmpty (Point 2 r :+ p) -> Tree (Point 2 r :+ p)
    -- from the leftmost point. All of its edges are in the Delaunay triangulation
    """  #27 (line in Coconut source)
    _coconut_where_t_0 = delaunayTriangulation(points)  #29 (line in Coconut source)
    _coconut_where_ps_0 = _coconut_where_t_0.positions  #30 (line in Coconut source)
    _coconut_where_near_0 = collectby(  #31 (line in Coconut source)
        _coconut.operator.itemgetter((0)), [  #32 (line in Coconut source)
            edge  #34 (line in Coconut source)
            for i, j in _spanning(  #35 (line in Coconut source)
                sorted(  #36 (line in Coconut source)
                    edgesAsVertices(_coconut_where_t_0),  #37 (line in Coconut source)
                    key=(lambda ij: squaredEuclideanDist(_coconut_where_ps_0[ij[0]], _coconut_where_ps_0[ij[1]]))))  #38 (line in Coconut source)
            for edge in ((i, j), (j, i))]  #41 (line in Coconut source)
        , _coconut.operator.itemgetter((1)))  #42 (line in Coconut source)
    _coconut_where__grown_0 = lambda at: (  #45 (line in Coconut source)
        _coconut_where_ps_0[at[0]],  #46 (line in Coconut source)
        [(j, at[0]) for j in _coconut_where_near_0.get(at[0], []) if j != at[1]])  #47 (line in Coconut source)


    return _coconut_tail_call_of(unfoldTree)(_coconut_where__grown_0, (0, None))  #28 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(euclideanMST)  #23 (line in Coconut source)


class _Groups(_coconut.NamedTuple("_Groups", [("parents", 'Inttree'), ("sizes", 'Inttree')])):  #51 (line in Coconut source)
    """
    Which points are connected: each one's parent in a tree of those that are, and how many
    there are in a root's.
    """  #55 (line in Coconut source)

    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('parents', 'sizes')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        parents: Inttree  #51 (line in Coconut source)
        sizes: Inttree  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parents, sizes,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    @_coconut_tco  #57 (line in Coconut source)
    def root(self, i: int) -> int:  #57 (line in Coconut source)
        while True:  #57 (line in Coconut source)
            parent = lookup(i, self.parents, i)  #58 (line in Coconut source)
            if parent == i:  #59 (line in Coconut source)
                return i  #59 (line in Coconut source)
            _coconut_tre_method_0 = self.root  #59 (line in Coconut source)
            try:  #59 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #59 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #59 (line in Coconut source)
                _coconut_tre_check_0 = False  #59 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #59 (line in Coconut source)
                (i,) = (parent,)  #59 (line in Coconut source)
                continue  #59 (line in Coconut source)
            else:  #59 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(parent)  #59 (line in Coconut source)
            return None  #57 (line in Coconut source)

    if not TYPE_CHECKING:  #57 (line in Coconut source)
        global _coconut_recursive_func_0  #57 (line in Coconut source)
        _coconut_recursive_func_0 = root  #57 (line in Coconut source)


    def join(self, a: int, b: int) -> _Groups:  #61 (line in Coconut source)
        """Puts the smaller of the trees with these roots under the other."""  #62 (line in Coconut source)
        x, y = lookup(a, self.sizes, 1), lookup(b, self.sizes, 1)  #63 (line in Coconut source)
        small, large = (a, b) if x < y else (b, a)  #64 (line in Coconut source)
        return _Groups(  #65 (line in Coconut source)
            insert(small, large, self.parents), insert(large, x + y, self.sizes))  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parents', 'sizes'))  #65 (line in Coconut source)

def _spanning(edges: T.List[(_coconut.typing.Tuple[int, int])]) -> T.List[(_coconut.typing.Tuple[int, int])]:  #70 (line in Coconut source)
    """Kruskal's algorithm: the edges that connect what wasn't connected by shorter ones."""  #71 (line in Coconut source)
    _coconut_where_steps_0 = [*scan(_connected, edges, _Groups(None, None)),]  #77 (line in Coconut source)


    return [  #72 (line in Coconut source)
        edge  #73 (line in Coconut source)
        for edge, before, after in zip(edges, _coconut_where_steps_0, _coconut_where_steps_0[1:])  #74 (line in Coconut source)
        if before is not after]  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spanning)  #70 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def _connected(groups: _Groups, edge: (_coconut.typing.Tuple[int, int])) -> _Groups:  #80 (line in Coconut source)
    a, b = map(groups.root, edge)  #81 (line in Coconut source)
    if a == b:  #82 (line in Coconut source)
        return groups  #82 (line in Coconut source)
    return _coconut_tail_call_of(groups.join)(a, b)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #80 (line in Coconut source)


__all__ = [  #85 (line in Coconut source)
    "euclideanMST",]  #86 (line in Coconut source)
