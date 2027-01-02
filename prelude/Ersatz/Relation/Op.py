#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcd56c2f2

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Ersatz/Relation/Op.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Relation.Op: relations made from others.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import error  #7 (line in Coconut source)
from prelude.Ersatz.Bit import and_  #8 (line in Coconut source)
from prelude.Ersatz.Bit import not_  #8 (line in Coconut source)
from prelude.Ersatz.Bit import or_  #8 (line in Coconut source)
from prelude.Ersatz.Relation.Data import at  #9 (line in Coconut source)
from prelude.Ersatz.Relation.Data import bounds  #9 (line in Coconut source)
from prelude.Ersatz.Relation.Data import buildFrom  #9 (line in Coconut source)
from prelude.Ersatz.Relation.Data import codomain  #9 (line in Coconut source)
from prelude.Ersatz.Relation.Data import identity  #9 (line in Coconut source)
from prelude.Ersatz.Relation.Data import Relation  #9 (line in Coconut source)
from prelude.Ersatz.Relation.Data import universe  #9 (line in Coconut source)


@_coconut_tco  #14 (line in Coconut source)
def mirror(r: Relation) -> Relation:  #14 (line in Coconut source)
    """
    mirror :: (Ix a, Ix b) => Relation a b -> Relation b a
    """  #17 (line in Coconut source)
    _coconut_where_least_0, _coconut_where_greatest_0 = bounds(r)  #19 (line in Coconut source)


    return _coconut_tail_call_of(buildFrom)((_coconut_where_least_0[::-1], _coconut_where_greatest_0[::-1]), lambda pair: at(r, pair[::-1]))  #18 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mirror)  #14 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def complement(r: Relation) -> Relation:  #22 (line in Coconut source)
    """
    complement :: (Ix a, Ix b) => Relation a b -> Relation a b
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(Relation)(r.getArray.__fmap__(not_))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complement)  #22 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def difference(r: Relation, s: Relation) -> Relation:  #29 (line in Coconut source)
    """
    difference :: (Ix a, Ix b) => Relation a b -> Relation a b -> Relation a b
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of((intersection))(r, complement(s))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def _pairwise(op: _coconut.typing.Callable[[T.Any, T.Any], T.Any], r: Relation, s: Relation) -> Relation:  #36 (line in Coconut source)
    if bounds(r) == bounds(s):  #38 (line in Coconut source)
        return _coconut_tail_call_of(buildFrom)(bounds(r), lambda pair: op(at(r, pair), at(s, pair)))  #37 (line in Coconut source)
    return _coconut_tail_call_of(error)("Relations don't have the same bounds!")  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairwise)  #36 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def union(r: Relation, s: Relation) -> Relation:  #43 (line in Coconut source)
    """
    union :: (Ix a, Ix b) => Relation a b -> Relation a b -> Relation a b
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(_pairwise)((_coconut.operator.or_), r, s)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #43 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def intersection(r: Relation, s: Relation) -> Relation:  #50 (line in Coconut source)
    """
    intersection :: (Ix a, Ix b) => Relation a b -> Relation a b -> Relation a b
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(_pairwise)((_coconut.operator.and_), r, s)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def product(r: Relation, s: Relation) -> Relation:  #57 (line in Coconut source)
    """
    product :: (Ix a, Ix b, Ix c) => Relation a b -> Relation b c -> Relation a c
    -- the pairs that something in the middle joins
    """  #61 (line in Coconut source)
    (_coconut_where_left_0, _coconut_where_low_0), (_coconut_where_right_0, _coconut_where_high_0) = bounds(r)  #67 (line in Coconut source)
    _coconut_where_between_0 = (_coconut_where_low_0, _coconut_where_high_0)  #68 (line in Coconut source)
    _coconut_where_bottom_0, _coconut_where_top_0 = bounds(s)[0][1], bounds(s)[1][1]  #69 (line in Coconut source)


    if _coconut_where_between_0 == (bounds(s)[0][0], bounds(s)[1][0]):  #64 (line in Coconut source)
        return _coconut_tail_call_of(buildFrom)(((_coconut_where_left_0, _coconut_where_bottom_0), (_coconut_where_right_0, _coconut_where_top_0)), _coconut_partial(_through, r, s, codomain(r)))  #63 (line in Coconut source)
    return _coconut_tail_call_of(error)("Codomain of first relation must equal domain of second relation!")  #65 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #57 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _through(  #72 (line in Coconut source)
    r: Relation,  #73 (line in Coconut source)
    s: Relation,  #74 (line in Coconut source)
    middle: T.List[T.Any],  #75 (line in Coconut source)
    pair: (_coconut.typing.Tuple[T.Any, T.Any])  #76 (line in Coconut source)
    ) -> T.Any:  #77 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_z_0 = pair  #79 (line in Coconut source)


    return _coconut_tail_call_of(or_)([and_([at(r, (_coconut_where_x_0, y)), at(s, (y, _coconut_where_z_0))]) for y in middle])  #78 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #72 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def power(n: int, r: Relation) -> Relation:  #82 (line in Coconut source)
        """
    power :: Ix a => Int -> Relation a a -> Relation a a
    """  #82 (line in Coconut source)

        if n == 0:  #87 (line in Coconut source)
            return identity(bounds(r))  #87 (line in Coconut source)
        if n == 1:  #88 (line in Coconut source)
            return r  #88 (line in Coconut source)
        _coconut_where_half_0 = power(n // 2, r)  #90 (line in Coconut source)
        _coconut_where_square_0 = (product)(_coconut_where_half_0, _coconut_where_half_0)  #91 (line in Coconut source)


        return ((product)(_coconut_where_square_0, r) if n % 2 else _coconut_where_square_0)  #89 (line in Coconut source)

else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('0 n, r', {"n": 'int', "r": 'Relation', "return": 'Relation'})  #82 (line in Coconut source)
    def power(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """
    power :: Ix a => Int -> Relation a a -> Relation a a
    """  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #87 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #87 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_0  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                r = _coconut_match_set_name_r  #87 (line in Coconut source)

                return _coconut_tail_call_of(identity)(bounds(r))  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #88 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #88 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_1  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                r = _coconut_match_set_name_r  #88 (line in Coconut source)

                return r  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #89 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #89 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_2  #89 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_3  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                n = _coconut_match_set_name_n  #89 (line in Coconut source)
                r = _coconut_match_set_name_r  #89 (line in Coconut source)

                _coconut_where_half_0 = power(n // 2, r)  #90 (line in Coconut source)
                _coconut_where_square_0 = (product)(_coconut_where_half_0, _coconut_where_half_0)  #91 (line in Coconut source)


                if n % 2:  #89 (line in Coconut source)
                    return _coconut_tail_call_of((product))(_coconut_where_square_0, r)  #89 (line in Coconut source)
                return _coconut_where_square_0  #89 (line in Coconut source)


        if _coconut_match_check_0 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def power', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




@_coconut_tco  #94 (line in Coconut source)
def reflexive_closure(r: Relation) -> Relation:  #94 (line in Coconut source)
    """
    reflexive_closure :: Ix a => Relation a a -> Relation a a
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of((union))(r, identity(bounds(r)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflexive_closure)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def symmetric_closure(r: Relation) -> Relation:  #101 (line in Coconut source)
    """
    symmetric_closure :: Ix a => Relation a a -> Relation a a
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of((union))(r, mirror(r))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetric_closure)  #101 (line in Coconut source)


def transitive_closure(r: Relation) -> Relation:  #108 (line in Coconut source)
    """
    transitive_closure :: Ix a => Relation a a -> Relation a a
    -- by Warshall's algorithm: the paths through the first value, then the first two, …
    """  #112 (line in Coconut source)
    return reduce(_past, universe(r), r)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitive_closure)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def _past(r: Relation, middle: T.Any) -> Relation:  #116 (line in Coconut source)
    return _coconut_tail_call_of(buildFrom)(  #117 (line in Coconut source)
        bounds(r),  #118 (line in Coconut source)
        lambda pair: at(r, pair) | (at(r, (pair[0], middle)) & at(r, (middle, pair[1]))))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_past)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def transitive_reflexive_closure(r: Relation) -> Relation:  #123 (line in Coconut source)
    """
    transitive_reflexive_closure :: Ix a => Relation a a -> Relation a a
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of((union))(transitive_closure(r), identity(bounds(r)))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitive_reflexive_closure)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def equivalence_closure(r: Relation) -> Relation:  #130 (line in Coconut source)
    """
    equivalence_closure :: Ix a => Relation a a -> Relation a a
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of((transitive_reflexive_closure))(  #134 (line in Coconut source)
        (symmetric_closure)(r))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equivalence_closure)  #130 (line in Coconut source)


__all__ = [  #141 (line in Coconut source)
    "mirror",  #142 (line in Coconut source)
    "union",  #143 (line in Coconut source)
    "complement",  #144 (line in Coconut source)
    "difference",  #145 (line in Coconut source)
    "product",  #146 (line in Coconut source)
    "power",  #147 (line in Coconut source)
    "intersection",  #148 (line in Coconut source)
    "reflexive_closure",  #149 (line in Coconut source)
    "symmetric_closure",  #150 (line in Coconut source)
    "transitive_closure",  #151 (line in Coconut source)
    "transitive_reflexive_closure",  #152 (line in Coconut source)
    "equivalence_closure"]  #153 (line in Coconut source)
