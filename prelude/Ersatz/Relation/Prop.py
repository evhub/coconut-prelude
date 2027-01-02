#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3aefa7b4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Ersatz/Relation/Prop.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Relation.Prop: properties that a relation can be asserted to have.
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



from prelude.base.types import error  #5 (line in Coconut source)
from prelude.Ersatz.Bit import and_  #6 (line in Coconut source)
from prelude.Ersatz.Bit import Bit  #6 (line in Coconut source)
from prelude.Ersatz.Bit import nor  #6 (line in Coconut source)
from prelude.Ersatz.Bit import _coconut_op_U3d_U3d_U3e  #6 (line in Coconut source)
from prelude.Ersatz.Counting import atleast  #7 (line in Coconut source)
from prelude.Ersatz.Counting import atmost  #7 (line in Coconut source)
from prelude.Ersatz.Counting import exactly  #7 (line in Coconut source)
from prelude.Ersatz.Relation.Data import at  #8 (line in Coconut source)
from prelude.Ersatz.Relation.Data import bounds  #8 (line in Coconut source)
from prelude.Ersatz.Relation.Data import codomain  #8 (line in Coconut source)
from prelude.Ersatz.Relation.Data import domain  #8 (line in Coconut source)
from prelude.Ersatz.Relation.Data import elems  #8 (line in Coconut source)
from prelude.Ersatz.Relation.Data import identity  #8 (line in Coconut source)
from prelude.Ersatz.Relation.Data import indices  #8 (line in Coconut source)
from prelude.Ersatz.Relation.Data import Relation  #8 (line in Coconut source)
from prelude.Ersatz.Relation.Op import complement  #11 (line in Coconut source)
from prelude.Ersatz.Relation.Op import intersection  #11 (line in Coconut source)
from prelude.Ersatz.Relation.Op import mirror  #11 (line in Coconut source)
from prelude.Ersatz.Relation.Op import product  #11 (line in Coconut source)
from prelude.Ersatz.Relation.Op import symmetric_closure  #11 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def implies(r: Relation, s: Relation) -> Bit:  #20 (line in Coconut source)
    """
    implies :: (Ix a, Ix b) => Relation a b -> Relation a b -> Bit
    -- whether every pair of one is also in the other
    """  #24 (line in Coconut source)
    if bounds(r) == bounds(s):  #27 (line in Coconut source)
        return _coconut_tail_call_of(and_)([(_coconut_op_U3d_U3d_U3e)(at(r, pair), at(s, pair)) for pair in indices(r)])  #26 (line in Coconut source)
    return _coconut_tail_call_of(error)("Relations don't have the same bounds!")  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #20 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def empty(r: Relation) -> Bit:  #32 (line in Coconut source)
    """
    empty :: (Ix a, Ix b) => Relation a b -> Bit
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of((nor))(  #36 (line in Coconut source)
        (elems)(r))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty)  #32 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def complete(r: Relation) -> Bit:  #43 (line in Coconut source)
    """
    complete :: (Ix a, Ix b) => Relation a b -> Bit
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of((empty))(  #47 (line in Coconut source)
        (complement)(r))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complete)  #43 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def total(r: Relation) -> Bit:  #54 (line in Coconut source)
    """
    total :: Ix a => Relation a a -> Bit
    -- whether any two values are related, in one order or the other
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of((complete))(  #59 (line in Coconut source)
        (symmetric_closure)(r))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(total)  #54 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def disjoint(r: Relation, s: Relation) -> Bit:  #66 (line in Coconut source)
    """
    disjoint :: (Ix a, Ix b) => Relation a b -> Relation a b -> Bit
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of((empty))(((intersection)(r, s)))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoint)  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def symmetric(r: Relation) -> Bit:  #73 (line in Coconut source)
    """
    symmetric :: Ix a => Relation a a -> Bit
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of((implies))(r, mirror(r))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetric)  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def anti_symmetric(r: Relation) -> Bit:  #80 (line in Coconut source)
    """
    anti_symmetric :: Ix a => Relation a a -> Bit
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of((implies))(((intersection)(r, mirror(r))), identity(bounds(r)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anti_symmetric)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def irreflexive(r: Relation) -> Bit:  #87 (line in Coconut source)
    """
    irreflexive :: Ix a => Relation a a -> Bit
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of((disjoint))(identity(bounds(r)), r)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(irreflexive)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def reflexive(r: Relation) -> Bit:  #94 (line in Coconut source)
    """
    reflexive :: Ix a => Relation a a -> Bit
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of((implies))(identity(bounds(r)), r)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflexive)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def transitive(r: Relation) -> Bit:  #101 (line in Coconut source)
    """
    transitive :: Ix a => Relation a a -> Bit
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of((implies))(((product)(r, r)), r)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitive)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _out_degree(  #108 (line in Coconut source)
    limit: _coconut.typing.Callable[[int, _coconut.typing.Iterable[Bit]], Bit],  #109 (line in Coconut source)
    n: int,  #110 (line in Coconut source)
    r: Relation  #111 (line in Coconut source)
    ) -> Bit:  #112 (line in Coconut source)
    """That each value on the left is related to some number of the ones on the right."""  #113 (line in Coconut source)
    return _coconut_tail_call_of(and_)([limit(n, [at(r, (x, y)) for y in codomain(r)]) for x in domain(r)])  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_out_degree)  #108 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def regular_out_degree(n: int, r: Relation) -> Bit:  #117 (line in Coconut source)
    """
    regular_out_degree :: (Ix a, Ix b) => Int -> Relation a b -> Bit
    -- that each value on the left is in n pairs
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(_out_degree)(exactly, n, r)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(regular_out_degree)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def max_out_degree(n: int, r: Relation) -> Bit:  #125 (line in Coconut source)
    """
    max_out_degree :: (Ix a, Ix b) => Int -> Relation a b -> Bit
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(_out_degree)(atmost, n, r)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(max_out_degree)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def min_out_degree(n: int, r: Relation) -> Bit:  #132 (line in Coconut source)
    """
    min_out_degree :: (Ix a, Ix b) => Int -> Relation a b -> Bit
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(_out_degree)(atleast, n, r)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(min_out_degree)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def regular_in_degree(n: int, r: Relation) -> Bit:  #139 (line in Coconut source)
    """
    regular_in_degree :: (Ix a, Ix b) => Int -> Relation a b -> Bit
    -- that each value on the right is in n pairs
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(regular_out_degree)(n, mirror(r))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(regular_in_degree)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def max_in_degree(n: int, r: Relation) -> Bit:  #147 (line in Coconut source)
    """
    max_in_degree :: (Ix a, Ix b) => Int -> Relation a b -> Bit
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(max_out_degree)(n, mirror(r))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(max_in_degree)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def min_in_degree(n: int, r: Relation) -> Bit:  #154 (line in Coconut source)
    """
    min_in_degree :: (Ix a, Ix b) => Int -> Relation a b -> Bit
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(min_out_degree)(n, mirror(r))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(min_in_degree)  #154 (line in Coconut source)


def regular(n: int, r: Relation) -> Bit:  #161 (line in Coconut source)
    """
    regular :: (Ix a, Ix b) => Int -> Relation a b -> Bit
    """  #164 (line in Coconut source)
    return regular_in_degree(n, r) & regular_out_degree(n, r)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(regular)  #161 (line in Coconut source)


__all__ = [  #168 (line in Coconut source)
    "implies",  #169 (line in Coconut source)
    "symmetric",  #170 (line in Coconut source)
    "anti_symmetric",  #171 (line in Coconut source)
    "transitive",  #172 (line in Coconut source)
    "irreflexive",  #173 (line in Coconut source)
    "reflexive",  #174 (line in Coconut source)
    "regular",  #175 (line in Coconut source)
    "regular_in_degree",  #176 (line in Coconut source)
    "regular_out_degree",  #177 (line in Coconut source)
    "max_in_degree",  #178 (line in Coconut source)
    "min_in_degree",  #179 (line in Coconut source)
    "max_out_degree",  #180 (line in Coconut source)
    "min_out_degree",  #181 (line in Coconut source)
    "empty",  #182 (line in Coconut source)
    "complete",  #183 (line in Coconut source)
    "total",  #184 (line in Coconut source)
    "disjoint"]  #185 (line in Coconut source)
