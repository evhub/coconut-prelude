#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe6254e77

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Math/Combinat/Tableaux/LittlewoodRichardson.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Tableaux.LittlewoodRichardson: products of Schur functions, and
those of skew partitions, as sums of others.

    from prelude.Math.Combinat.Partitions import Partition
    from prelude.Math.Combinat.Tableaux.LittlewoodRichardson import lrMult
    lrMult(Partition((1,)), Partition((1,)))     # s[1] * s[1] is s[2] + s[1, 1]
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.Math.Combinat.Partitions.Integer import emptyPartition  #12 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import isSubPartitionOf  #12 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Integer import Partition  #12 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Skew import fromSkewPartition  #17 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Skew import mkSkewPartition  #17 (line in Coconut source)
from prelude.Math.Combinat.Partitions.Skew import SkewPartition  #17 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    Parts = _coconut.TypeAliasType("Parts", 'T.Tuple[int, ...]')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    Parts = _coconut_type_alias('Parts', 'T.Tuple[int, ...]', _coconut.globals())  #24 (line in Coconut source)

# (the letters in the row above, by their column)
if TYPE_CHECKING:  #26 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", 'T.Tuple[(_coconut.typing.Tuple[int, int]), ...]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    Row = _coconut_type_alias('Row', 'T.Tuple[(_coconut.typing.Tuple[int, int]), ...]', _coconut.globals())  #26 (line in Coconut source)



def _contents(  #29 (line in Coconut source)
    rows: T.Tuple[(_coconut.typing.Tuple[int, int]), ...],  #30 (line in Coconut source)
    start: Parts,  #31 (line in Coconut source)
    most: _coconut.typing.Optional[Parts]  #32 (line in Coconut source)
    ) -> T.Mapping[Parts, int]:  #33 (line in Coconut source)
    """
    How often each partition is a start with one more box in row i for each letter i, over the
    semistandard tableaux of a skew shape for which it's a partition (inside of the most that it
    can be) after every letter, of a row backwards and then of the next one.
    """  #38 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(content) for [_coconut_lambda_arg_0_0, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [content, _coconut_wildcard] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #40 (line in Coconut source)
    else:  #39 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #39 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_set_name_content = _coconut.unmatched  #39 (line in Coconut source)
                content = _coconut.unmatched  #40 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((content, _), _))', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #39 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((content, _), _))', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #39 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((content, _), _))', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)
            _coconut_match_set_name_content = _coconut_match_temp_1[0]  #39 (line in Coconut source)
            if _coconut_match_kwargs:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((content, _), _))', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)
            content = _coconut_match_set_name_content  #39 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #39 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((content, _), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #39 (line in Coconut source)
            return content  #40 (line in Coconut source)

    return collectby(  #39 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(content) for [_coconut_lambda_arg_0_0, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [content, _coconut_wildcard] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #40 (line in Coconut source)
        reduce(_coconut_partial(_next_row, most), rows, {(start, ()): 1}).items(),  #41 (line in Coconut source)
        value_func=_coconut.operator.itemgetter((1)),  #42 (line in Coconut source)
        reduce_func=(_coconut.operator.add))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #29 (line in Coconut source)


def _next_row(  #47 (line in Coconut source)
    most: _coconut.typing.Optional[Parts],  #48 (line in Coconut source)
    counts: T.Mapping[(_coconut.typing.Tuple[Parts, Row]), int],  #49 (line in Coconut source)
    cut_and_size: (_coconut.typing.Tuple[int, int])  #50 (line in Coconut source)
    ) -> T.Mapping[(_coconut.typing.Tuple[Parts, Row]), int]:  #51 (line in Coconut source)
    cut, size = cut_and_size  #52 (line in Coconut source)
    return collectby(  #53 (line in Coconut source)
        _coconut.operator.itemgetter((0)), (  #54 (line in Coconut source)
            (found, n)  #56 (line in Coconut source)
            for (content, above), n in counts.items()  #57 (line in Coconut source)
            for found in _filled(most, content, dict(above), cut + size, cut, None)),  #58 (line in Coconut source)
        value_func=_coconut.operator.itemgetter((1)),  #60 (line in Coconut source)
        reduce_func=(_coconut.operator.add))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_row)  #47 (line in Coconut source)


def _filled(  #65 (line in Coconut source)
    most: _coconut.typing.Optional[Parts],  #66 (line in Coconut source)
    content: Parts,  #67 (line in Coconut source)
    above: T.Mapping[int, int],  #68 (line in Coconut source)
    column: int,  #69 (line in Coconut source)
    cut: int,  #70 (line in Coconut source)
    right: _coconut.typing.Optional[int]  #71 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[Parts, Row])]:  #72 (line in Coconut source)
    """Every way to fill a row, from a column to the left."""  #73 (line in Coconut source)
    return [  #74 (line in Coconut source)
        (after, ((column, letter), *rest))  #75 (line in Coconut source)
        for letter in range(  #76 (line in Coconut source)
            above.get(column, 0) + 1,  #77 (line in Coconut source)
            min(len(content) + 1, len(content) + 1 if right is None else right) + 1)  #78 (line in Coconut source)
        for having in (sum(content[letter - 1:letter]),)  #80 (line in Coconut source)
        if letter == 1 or content[letter - 2] > having  #81 (line in Coconut source)
        if most is None or having < sum(most[letter - 1:letter])  #82 (line in Coconut source)
        for after, rest in _filled(  #83 (line in Coconut source)
            most,  #84 (line in Coconut source)
            (*content[:letter - 1], having + 1, *content[letter:]),  #85 (line in Coconut source)
            above,  #86 (line in Coconut source)
            column - 1,  #87 (line in Coconut source)
            cut,  #88 (line in Coconut source)
            letter)  #89 (line in Coconut source)
        ] if column > cut else [(content, ()),]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #65 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _partitions(counts: T.Mapping[Parts, int]) -> T.Mapping[Partition, int]:  #94 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({Partition(parts): n for parts, n in counts.items()})  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_partitions)  #94 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def lrRule(skew: SkewPartition) -> T.Mapping[Partition, int]:  #98 (line in Coconut source)
    """
    lrRule :: SkewPartition -> Map Partition Int
    -- the Schur functions whose sum is a skew one, s[lambda/mu]
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(_partitions)(_contents(skew.rows, (), None))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lrRule)  #98 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def lrMult(p: Partition, q: Partition) -> T.Mapping[Partition, int]:  #106 (line in Coconut source)
    """
    lrMult :: Partition -> Partition -> Map Partition Int
    -- the Schur functions whose sum is s[p] * s[q]
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(_partitions)(_contents(tuple(((0, part) for part in p.parts)), q.parts, None))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lrMult)  #106 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def lrScalar(skew1: SkewPartition, skew2: SkewPartition) -> int:  #114 (line in Coconut source)
    """
    lrScalar :: SkewPartition -> SkewPartition -> Int
    -- the Hall inner product of two skew Schur functions
    """  #118 (line in Coconut source)
    outer, inner = fromSkewPartition(skew2)  #119 (line in Coconut source)
    return _coconut_tail_call_of(_contents(skew1.rows, inner.parts, outer.parts).get)(outer.parts, 0)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lrScalar)  #114 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def lrCoeff(p: Partition, factors: (_coconut.typing.Tuple[Partition, Partition])) -> int:  #123 (line in Coconut source)
    """
    lrCoeff :: Partition -> (Partition, Partition) -> Int
    -- how often s[p] is in the product of two others
    """  #127 (line in Coconut source)
    q, r = factors  #128 (line in Coconut source)
    if isSubPartitionOf(r, p):  #129 (line in Coconut source)
        return _coconut_tail_call_of(lrCoeff_)(mkSkewPartition((p, r)), q)  #129 (line in Coconut source)
    return 0  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lrCoeff)  #123 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def lrCoeff_(skew: SkewPartition, p: Partition) -> int:  #132 (line in Coconut source)
    """
    lrCoeff' :: SkewPartition -> Partition -> Int
    -- how often s[p] is in a skew Schur function
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(lrScalar)(skew, mkSkewPartition((p, emptyPartition)))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lrCoeff_)  #132 (line in Coconut source)


__all__ = [  #140 (line in Coconut source)
    "lrRule",  #141 (line in Coconut source)
    "lrMult",  #142 (line in Coconut source)
    "lrScalar",  #143 (line in Coconut source)
    "lrCoeff",  #144 (line in Coconut source)
    "lrCoeff_"]  #145 (line in Coconut source)
