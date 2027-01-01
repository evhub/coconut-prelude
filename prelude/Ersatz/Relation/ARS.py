#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5eb3cedd

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Ersatz/Relation/ARS.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Relation.ARS: relations as abstract rewriting systems, where r relates
each value to the ones that it can be rewritten to in one step.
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

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Control.Monad.State import State  #10 (line in Coconut source)
from prelude.Ersatz.Bit import all  #11 (line in Coconut source)
from prelude.Ersatz.Bit import and_  #11 (line in Coconut source)
from prelude.Ersatz.Bit import assert_  #11 (line in Coconut source)
from prelude.Ersatz.Bit import Bit  #11 (line in Coconut source)
from prelude.Ersatz.Bit import nor  #11 (line in Coconut source)
from prelude.Ersatz.Bit import not_  #11 (line in Coconut source)
from prelude.Ersatz.Bit import _coconut_op_U3d_U3d_U3e  #11 (line in Coconut source)
from prelude.Ersatz.Equatable import _coconut_op_U3d_U3d_U3d  #12 (line in Coconut source)
from prelude.Ersatz.Relation.Data import at  #13 (line in Coconut source)
from prelude.Ersatz.Relation.Data import bounds  #13 (line in Coconut source)
from prelude.Ersatz.Relation.Data import codomain  #13 (line in Coconut source)
from prelude.Ersatz.Relation.Data import elems  #13 (line in Coconut source)
from prelude.Ersatz.Relation.Data import indices  #13 (line in Coconut source)
from prelude.Ersatz.Relation.Data import is_homogeneous  #13 (line in Coconut source)
from prelude.Ersatz.Relation.Data import Relation  #13 (line in Coconut source)
from prelude.Ersatz.Relation.Data import relation  #13 (line in Coconut source)
from prelude.Ersatz.Relation.Data import universe  #13 (line in Coconut source)
from prelude.Ersatz.Relation.Op import equivalence_closure  #16 (line in Coconut source)
from prelude.Ersatz.Relation.Op import mirror  #16 (line in Coconut source)
from prelude.Ersatz.Relation.Op import product  #16 (line in Coconut source)
from prelude.Ersatz.Relation.Op import transitive_closure  #16 (line in Coconut source)
from prelude.Ersatz.Relation.Op import transitive_reflexive_closure  #16 (line in Coconut source)
from prelude.Ersatz.Relation.Prop import complete  #23 (line in Coconut source)
from prelude.Ersatz.Relation.Prop import implies  #23 (line in Coconut source)
from prelude.Ersatz.Relation.Prop import irreflexive  #23 (line in Coconut source)
from prelude.Ersatz.Relation.Prop import transitive  #23 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def terminating(r: Relation) -> Bit:  #26 (line in Coconut source)
    """
    terminating :: Ix a => Relation a a -> Bit
    -- whether nothing can be rewritten forever
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of((irreflexive))(  #31 (line in Coconut source)
        (transitive_closure)(r))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(terminating)  #26 (line in Coconut source)


@do  #38 (line in Coconut source)
@_coconut_lazy_annotated  #39 (line in Coconut source)
async def assert_terminating(r: Relation) -> State[T.Any, Unit]:  #39 (line in Coconut source)
    """
    assert_terminating :: (Ix a, MonadSAT s m) => Relation a a -> m ()
    -- the same, with fewer clauses: that there's an order in which every step goes down
    """  #43 (line in Coconut source)
    s = await relation(bounds(r))  #44 (line in Coconut source)
    return assert_(and_([transitive(s), irreflexive(s), implies(r, s)]))  #45 (line in Coconut source)



@_coconut_tco  #48 (line in Coconut source)
def peak(r: Relation, s: Relation) -> Relation:  #48 (line in Coconut source)
    """
    peak :: Ix a => Relation a a -> Relation a a -> Relation a a
    -- what can be reached from the same value, by a step of r and one of s
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of((product))(mirror(r), s)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peak)  #48 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def valley(r: Relation, s: Relation) -> Relation:  #56 (line in Coconut source)
    """
    valley :: Ix a => Relation a a -> Relation a a -> Relation a a
    -- what can reach the same value
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of((product))(r, mirror(s))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valley)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def locally_confluent(r: Relation) -> Bit:  #64 (line in Coconut source)
    """
    locally_confluent :: Ix a => Relation a a -> Bit
    -- whether what one step can make different can always be made the same again
    """  #68 (line in Coconut source)
    _coconut_where_steps_0 = transitive_reflexive_closure(r)  #70 (line in Coconut source)


    return _coconut_tail_call_of((implies))(peak(r, r), valley(_coconut_where_steps_0, _coconut_where_steps_0))  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(locally_confluent)  #64 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def confluent(r: Relation) -> Bit:  #73 (line in Coconut source)
    """
    confluent :: Ix a => Relation a a -> Bit
    -- the same, of any number of steps
    """  #77 (line in Coconut source)
    _coconut_where_steps_1 = transitive_reflexive_closure(r)  #79 (line in Coconut source)


    return _coconut_tail_call_of((implies))(peak(_coconut_where_steps_1, _coconut_where_steps_1), valley(_coconut_where_steps_1, _coconut_where_steps_1))  #78 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(confluent)  #73 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def semiconfluent(r: Relation) -> Bit:  #82 (line in Coconut source)
    """
    semiconfluent :: Ix a => Relation a a -> Bit
    -- equivalent to confluent, but smaller
    """  #86 (line in Coconut source)
    _coconut_where_steps_2 = transitive_reflexive_closure(r)  #88 (line in Coconut source)


    return _coconut_tail_call_of((implies))(peak(r, _coconut_where_steps_2), valley(_coconut_where_steps_2, _coconut_where_steps_2))  #87 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiconfluent)  #82 (line in Coconut source)


def convergent(r: Relation) -> Bit:  #91 (line in Coconut source)
    """
    convergent :: Ix a => Relation a a -> Bit
    -- whether everything has exactly one normal form
    """  #95 (line in Coconut source)
    return terminating(r) & locally_confluent(r)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convergent)  #91 (line in Coconut source)


@do  #99 (line in Coconut source)
@_coconut_lazy_annotated  #100 (line in Coconut source)
async def assert_convergent(r: Relation) -> State[T.Any, Unit]:  #100 (line in Coconut source)
    """
    assert_convergent :: (Ix a, MonadSAT s m) => Relation a a -> m ()
    -- the same, with fewer clauses
    """  #104 (line in Coconut source)
    s = await relation(bounds(r))  #105 (line in Coconut source)
    normal = await relation(bounds(r))  #106 (line in Coconut source)
    return assert_(and_([  #107 (line in Coconut source)
        transitive(s),  #108 (line in Coconut source)
        irreflexive(s),  #109 (line in Coconut source)
        implies(r, s),  #110 (line in Coconut source)
        all((lambda x: (_coconut_op_U3d_U3d_U3e)(is_nf(x, r), at(normal, (x, x)))), universe(r)),  #111 (line in Coconut source)
        and_([  #112 (line in Coconut source)
            (_coconut_op_U3d_U3d_U3e)((at(s, (x, y)) & at(normal, (y, y))), at(normal, (x, y)))  #113 (line in Coconut source)
            for x, y in indices(r)]),  #114 (line in Coconut source)
        nor(  #116 (line in Coconut source)
            (at(normal, (x, y)) & at(normal, (x, z))  #117 (line in Coconut source)
            for x, y in indices(r)  #118 (line in Coconut source)
            for z in universe(r)  #119 (line in Coconut source)
            if y != z))]))  #120 (line in Coconut source)



@_coconut_tco  #125 (line in Coconut source)
def point_symmetric(r: Relation) -> Bit:  #125 (line in Coconut source)
    """
    point_symmetric :: Ix a => Relation a a -> Bit
    -- whether its table is the same when it's turned upside down
    """  #129 (line in Coconut source)
    if is_homogeneous(r):  #132 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U3d))(elems(r), elems(r)[::-1])  #131 (line in Coconut source)
    return _coconut_tail_call_of(error)("The domain must equal the codomain!")  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(point_symmetric)  #125 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def relative_to(r: Relation, s: Relation) -> Relation:  #137 (line in Coconut source)
    """
    relative_to :: Ix a => Relation a a -> Relation a a -> Relation a a
    -- a step of r, with any number of s's before and after it
    """  #141 (line in Coconut source)
    _coconut_where_steps_3 = transitive_reflexive_closure(s)  #143 (line in Coconut source)


    return _coconut_tail_call_of((product))((product)(_coconut_where_steps_3, r), _coconut_where_steps_3)  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(relative_to)  #137 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def connected(r: Relation) -> Bit:  #146 (line in Coconut source)
    """
    connected :: Ix a => Relation a a -> Bit
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of((complete))(  #150 (line in Coconut source)
        (equivalence_closure)(r))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connected)  #146 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def is_nf(x: T.Any, r: Relation) -> Bit:  #157 (line in Coconut source)
    """
    is_nf :: Ix a => a -> Relation a a -> Bit
    -- whether x is a normal form, which can't be rewritten
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(nor)([at(r, (x, y)) for y in codomain(r)])  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_nf)  #157 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def nf_property(r: Relation) -> Bit:  #165 (line in Coconut source)
    """
    nf_property :: Ix a => Relation a a -> Bit
    -- whether what's equivalent to a normal form can be rewritten to it
    """  #169 (line in Coconut source)
    _coconut_where_steps_4 = transitive_reflexive_closure(r)  #173 (line in Coconut source)
    _coconut_where_same_0 = equivalence_closure(r)  #174 (line in Coconut source)


    return _coconut_tail_call_of(and_)([(_coconut_op_U3d_U3d_U3e)(  #170 (line in Coconut source)
        (is_nf(y, r) & at(_coconut_where_same_0, (x, y))), at(_coconut_where_steps_4, (x, y))) for x, y in indices(r)])  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nf_property)  #165 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def unique_nfs(r: Relation) -> Bit:  #177 (line in Coconut source)
    """
    unique_nfs :: Ix a => Relation a a -> Bit
    -- whether no two normal forms are equivalent
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(_unrelated_nfs)(r, equivalence_closure(r))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unique_nfs)  #177 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def unique_nfs_reduction(r: Relation) -> Bit:  #185 (line in Coconut source)
    """
    unique_nfs_reduction :: Ix a => Relation a a -> Bit
    -- whether nothing can be rewritten to two normal forms
    """  #189 (line in Coconut source)
    _coconut_where_steps_5 = transitive_reflexive_closure(r)  #191 (line in Coconut source)


    return _coconut_tail_call_of(_unrelated_nfs)(r, peak(_coconut_where_steps_5, _coconut_where_steps_5))  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unique_nfs_reduction)  #185 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _unrelated_nfs(r: Relation, related: Relation) -> Bit:  #194 (line in Coconut source)
    return _coconut_tail_call_of(and_)([(_coconut_op_U3d_U3d_U3e)(  #195 (line in Coconut source)
        (is_nf(x, r) & is_nf(y, r)), not_(at(related, (x, y))))  #196 (line in Coconut source)
        for x, y in indices(r)  #197 (line in Coconut source)
        if x < y])  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unrelated_nfs)  #194 (line in Coconut source)


__all__ = [  #202 (line in Coconut source)
    "terminating",  #203 (line in Coconut source)
    "assert_terminating",  #204 (line in Coconut source)
    "peak",  #205 (line in Coconut source)
    "valley",  #206 (line in Coconut source)
    "locally_confluent",  #207 (line in Coconut source)
    "confluent",  #208 (line in Coconut source)
    "semiconfluent",  #209 (line in Coconut source)
    "convergent",  #210 (line in Coconut source)
    "assert_convergent",  #211 (line in Coconut source)
    "point_symmetric",  #212 (line in Coconut source)
    "relative_to",  #213 (line in Coconut source)
    "connected",  #214 (line in Coconut source)
    "is_nf",  #215 (line in Coconut source)
    "nf_property",  #216 (line in Coconut source)
    "unique_nfs",  #217 (line in Coconut source)
    "unique_nfs_reduction"]  #218 (line in Coconut source)
