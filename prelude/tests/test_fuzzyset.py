#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd7ee796a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_fuzzyset.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.FuzzySet, many of them from the fuzzyset package's own tests."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.FuzzySet import FuzzySearch  #9 (line in Coconut source)
from prelude.Data.FuzzySet import FuzzySearchT  #9 (line in Coconut source)
from prelude.Data.FuzzySet import add as addM  #9 (line in Coconut source)
from prelude.Data.FuzzySet import add_  #9 (line in Coconut source)
from prelude.Data.FuzzySet import addMany as addManyM  #9 (line in Coconut source)
from prelude.Data.FuzzySet import addMany_  #9 (line in Coconut source)
from prelude.Data.FuzzySet import closestMatch as closestMatchM  #9 (line in Coconut source)
from prelude.Data.FuzzySet import closestMatchMin as closestMatchMinM  #9 (line in Coconut source)
from prelude.Data.FuzzySet import find as findM  #9 (line in Coconut source)
from prelude.Data.FuzzySet import findMin as findMinM  #9 (line in Coconut source)
from prelude.Data.FuzzySet import findOne as findOneM  #9 (line in Coconut source)
from prelude.Data.FuzzySet import findOneMin as findOneMinM  #9 (line in Coconut source)
from prelude.Data.FuzzySet import isEmpty as isEmptyM  #9 (line in Coconut source)
from prelude.Data.FuzzySet import runDefaultFuzzySearch  #9 (line in Coconut source)
from prelude.Data.FuzzySet import runDefaultFuzzySearchT  #9 (line in Coconut source)
from prelude.Data.FuzzySet import runFuzzySearch  #9 (line in Coconut source)
from prelude.Data.FuzzySet import runFuzzySearchT  #9 (line in Coconut source)
from prelude.Data.FuzzySet import size as sizeM  #9 (line in Coconut source)
from prelude.Data.FuzzySet import values as valuesM  #9 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import GramInfo  #30 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import distance  #30 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import getMatches  #30 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import grams  #30 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import gramVector  #30 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import matches  #30 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import norm  #30 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import normalized  #30 (line in Coconut source)
from prelude.Data.FuzzySet.Simple import _coconut_op_U3e_U2b_U3c  #33 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.FuzzySet.Simple")  # NOQA (all of it is tested)  #34 (line in Coconut source)
from prelude.Data.FuzzySet.Simple import *  # NOQA (all of it is tested)  #34 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #34 (line in Coconut source)
from prelude.base.classes import asTypeOf  #35 (line in Coconut source)
from prelude.base.classes import liftIO  #35 (line in Coconut source)
from prelude.base.classes import pure  #35 (line in Coconut source)
from prelude.base.io import IO  #36 (line in Coconut source)
from prelude.base.io import unIO  #36 (line in Coconut source)
from prelude.base.io import putStr  #36 (line in Coconut source)
from prelude.tests.helpers import raised  #37 (line in Coconut source)


_DETECTIVES = [  #40 (line in Coconut source)
    "Bruce Wayne", "Charlie Chan", "Frank Columbo", "Hercule Poirot", "Jane Marple",  #41 (line in Coconut source)
    "Lisbeth Salander", "Nancy Drew", "Nero Wolfe", "Perry Mason", "Philip Marlowe",  #42 (line in Coconut source)
    "Sherlock Holmes"]  #43 (line in Coconut source)

_STATES = [  #46 (line in Coconut source)
    "Alabama",  #47 (line in Coconut source)
    "Alaska",  #48 (line in Coconut source)
    "American Samoa",  #49 (line in Coconut source)
    "Arizona",  #50 (line in Coconut source)
    "Arkansas",  #51 (line in Coconut source)
    "California",  #52 (line in Coconut source)
    "Colorado",  #53 (line in Coconut source)
    "Connecticut",  #54 (line in Coconut source)
    "Delaware",  #55 (line in Coconut source)
    "District of Columbia",  #56 (line in Coconut source)
    "Florida",  #57 (line in Coconut source)
    "Georgia",  #58 (line in Coconut source)
    "Guam",  #59 (line in Coconut source)
    "Hawaii",  #60 (line in Coconut source)
    "Idaho",  #61 (line in Coconut source)
    "Illinois",  #62 (line in Coconut source)
    "Indiana",  #63 (line in Coconut source)
    "Iowa",  #64 (line in Coconut source)
    "Kansas",  #65 (line in Coconut source)
    "Kentucky",  #66 (line in Coconut source)
    "Louisiana",  #67 (line in Coconut source)
    "Maine",  #68 (line in Coconut source)
    "Maryland",  #69 (line in Coconut source)
    "Massachusetts",  #70 (line in Coconut source)
    "Michigan",  #71 (line in Coconut source)
    "Minnesota",  #72 (line in Coconut source)
    "Mississippi",  #73 (line in Coconut source)
    "Missouri",  #74 (line in Coconut source)
    "Montana",  #75 (line in Coconut source)
    "Nebraska",  #76 (line in Coconut source)
    "Nevada",  #77 (line in Coconut source)
    "New Hampshire",  #78 (line in Coconut source)
    "New Jersey",  #79 (line in Coconut source)
    "New Mexico",  #80 (line in Coconut source)
    "New York",  #81 (line in Coconut source)
    "North Carolina",  #82 (line in Coconut source)
    "North Dakota",  #83 (line in Coconut source)
    "Northern Marianas Islands",  #84 (line in Coconut source)
    "Ohio",  #85 (line in Coconut source)
    "Oklahoma",  #86 (line in Coconut source)
    "Oregon",  #87 (line in Coconut source)
    "Pennsylvania",  #88 (line in Coconut source)
    "Puerto Rico",  #89 (line in Coconut source)
    "Rhode Island",  #90 (line in Coconut source)
    "South Carolina",  #91 (line in Coconut source)
    "South Dakota",  #92 (line in Coconut source)
    "Tennessee",  #93 (line in Coconut source)
    "Texas",  #94 (line in Coconut source)
    "Utah",  #95 (line in Coconut source)
    "Vermont",  #96 (line in Coconut source)
    "Virginia",  #97 (line in Coconut source)
    "Virgin Islands",  #98 (line in Coconut source)
    "Washington",  #99 (line in Coconut source)
    "West Virginia",  #100 (line in Coconut source)
    "Wisconsin",  #101 (line in Coconut source)
    "Wyoming"]  #102 (line in Coconut source)

_SET1 = fromList(["Trent", "restaurant", "aunt", "Smarty Pants"])  #105 (line in Coconut source)
_SET2 = (_coconut_op_U3e_U2b_U3c)(_SET1, "cat")  #106 (line in Coconut source)
_SET3 = (_coconut_op_U3e_U2b_U3c)(_SET2, "polymorphic")  #107 (line in Coconut source)

_SETS = {  #109 (line in Coconut source)
    1: _SET1,  #110 (line in Coconut source)
    2: _SET2,  #111 (line in Coconut source)
    3: _SET3,  #112 (line in Coconut source)
    4: addMany(["Alaska", "Alabama", "Guam"], emptySet(2, 3, False)),  #113 (line in Coconut source)
    5: addMany(_STATES, emptySet(2, 3, False)),  #114 (line in Coconut source)
    6: fromList(_STATES),  #115 (line in Coconut source)
    7: addMany(_STATES, emptySet(2, 4, True))}  #116 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _about(found: _coconut.typing.Iterable[T.Any]) -> T.Any:  #120 (line in Coconut source)
    """Scores and what they're for, rounded so that they can be compared."""  #121 (line in Coconut source)
    return _coconut_tail_call_of((sorted))([(round(score, 9), x) for score, x in found], key=_coconut.operator.itemgetter((1)))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_about)  #120 (line in Coconut source)


@pytest.mark.parametrize(  #125 (line in Coconut source)
    "number, text, expected", [  #126 (line in Coconut source)
        (4, "flask", [(0.3651483716701107, "Alaska"),]),  #128 (line in Coconut source)
        (4, "lambda", [(0.40089186286863654, "Alabama"),]),  #129 (line in Coconut source)
        (4, "lambada", [(0.49999999999999999, "Alabama"),]),  #130 (line in Coconut source)
        (4, "alabama", [(1, "Alabama"),]),  #131 (line in Coconut source)
        (4, "al", [(0.4364357804719848, "Alaska"), (0.40824829046386296, "Alabama")]),  #132 (line in Coconut source)
        (4, "albama", [(0.6172133998483676, "Alabama"),]), (  #133 (line in Coconut source)
            4,  #135 (line in Coconut source)
            "Alabaska",  #136 (line in Coconut source)
            [(0.7216878364870323, "Alaska"), (0.5345224838248487, "Alabama")]),  #137 (line in Coconut source)
        (5, "homeland", [(0.37499999999999994, "Maryland"),]),  #139 (line in Coconut source)
        (5, "connectedcut", [(0.6963106238227914, "Connecticut"),]),  #140 (line in Coconut source)
        (5, "oregano", [(0.4629100498862757, "Oregon"),]), (  #141 (line in Coconut source)
            5,  #143 (line in Coconut source)
            "akeloxasas", [  #144 (line in Coconut source)
                (0.4622501635210243, "Arkansas"),  #146 (line in Coconut source)
                (0.45291081365783836, "Texas"),  #147 (line in Coconut source)
                (0.4193139346887673, "Kansas")]), (  #148 (line in Coconut source)
            5,  #152 (line in Coconut source)
            "alaskansas", [  #153 (line in Coconut source)
                (0.6454972243679029, "Kansas"),  #155 (line in Coconut source)
                (0.6454972243679029, "Alaska"),  #156 (line in Coconut source)
                (0.5590169943749475, "Arkansas")]), (  #157 (line in Coconut source)
            5,  #161 (line in Coconut source)
            "South", [  #162 (line in Coconut source)
                (0.5163977794943222, "South Dakota"),  #164 (line in Coconut source)
                (0.47809144373375745, "South Carolina")]),  #165 (line in Coconut source)
        (5, "penicillivania", [(0.46291004988627577, "Pennsylvania"),]), (  #168 (line in Coconut source)
            5,  #170 (line in Coconut source)
            "Michisota",  #171 (line in Coconut source)
            [(0.4714045207910316, "Michigan"), (0.4444444444444444, "Minnesota")]), (  #172 (line in Coconut source)
            5,  #175 (line in Coconut source)
            "New Mix", [  #176 (line in Coconut source)
                (0.47809144373375745, "New Mexico"),  #178 (line in Coconut source)
                (0.40089186286863654, "New York"),  #179 (line in Coconut source)
                (0.35856858280031806, "New Jersey")]),  #180 (line in Coconut source)
        (5, "Waioming", [(0.5345224838248487, "Wyoming"),]), (  #183 (line in Coconut source)
            5,  #185 (line in Coconut source)
            "Landland",  #186 (line in Coconut source)
            [(0.5103103630798287, "Maryland"), (0.41666666666666674, "Rhode Island")]),  #187 (line in Coconut source)
        (6, "wyome", [(0.5714285714285714, "Wyoming"),]), (  #189 (line in Coconut source)
            6,  #191 (line in Coconut source)
            "Louisianaland", [  #192 (line in Coconut source)
                (0.6923076923076923, "Louisiana"),  #194 (line in Coconut source)
                (0.3846153846153846, "Maryland"),  #195 (line in Coconut source)
                (0.3846153846153846, "Rhode Island"),  #196 (line in Coconut source)
                (0.36, "Northern Marianas Islands")]),  #197 (line in Coconut source)
        (6, "ia", [(0.5, "Iowa"), (0.4, "Idaho")]), (  #200 (line in Coconut source)
            6,  #202 (line in Coconut source)
            "flaska", [  #203 (line in Coconut source)
                (0.8333333333333334, "Alaska"),  #205 (line in Coconut source)
                (0.5, "Nebraska"),  #206 (line in Coconut source)
                (0.4285714285714286, "Florida")]), (  #207 (line in Coconut source)
            7,  #211 (line in Coconut source)
            "Alaskansas",  #212 (line in Coconut source)
            [(0.7, "Arkansas"), (0.6, "Kansas"), (0.6, "Alaska"), (0.5, "Alabama")]), (  #213 (line in Coconut source)
            7,  #216 (line in Coconut source)
            "Transylvania",  #217 (line in Coconut source)
            [(0.75, "Pennsylvania"), (0.33333333333333337, "California")])])  #218 (line in Coconut source)
@_coconut_lazy_annotated  #222 (line in Coconut source)
def test_find(number: int, text: str, expected: T.List[(_coconut.typing.Tuple[float, str])]) -> None:  #222 (line in Coconut source)
    found = find(text, _SETS[number])  #223 (line in Coconut source)
    assert _about(found) == _about(expected)  #224 (line in Coconut source)
    if TYPE_CHECKING:  #225 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(-score) for [score, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #225 (line in Coconut source)
    else:  #225 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #225 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_set_name_score = _coconut.unmatched  #225 (line in Coconut source)
                score = _coconut.unmatched  #225 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #225 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((score, _))', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #225 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #225 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((score, _))', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)
            _coconut_match_set_name_score = _coconut_match_temp_0[0]  #225 (line in Coconut source)
            if _coconut_match_kwargs:  #225 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((score, _))', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)
            score = _coconut_match_set_name_score  #225 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #225 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((score, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #225 (line in Coconut source)
            return -score  #225 (line in Coconut source)

    assert found == sorted(found, key=((lambda _coconut_lambda_arg_0: ([(-score) for [score, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #225 (line in Coconut source)
    assert findOne(text, _SETS[number]) == (Just(found[0]) if found else nothing)  #226 (line in Coconut source)
    assert closestMatch(text, _SETS[number]) == (Just(found[0][1]) if found else nothing)  #227 (line in Coconut source)



@pytest.mark.parametrize(  #230 (line in Coconut source)
    "number, text, size, expected", [  #231 (line in Coconut source)
        (1, "ant", 3, {"trent": 1, "restaurant": 2, "aunt": 1, "smarty pants": 1}),  #233 (line in Coconut source)
        (1, "pant", 3, {"trent": 1, "restaurant": 2, "aunt": 1, "smarty pants": 2}),  #234 (line in Coconut source)
        (1, "pants", 3, {"restaurant": 1, "smarty pants": 4}),  #235 (line in Coconut source)
        (1, "tre", 3, {"trent": 2}),  #236 (line in Coconut source)
        (1, "xxx", 3, {}),  #237 (line in Coconut source)
        (1, "xxx", 2, {}),  #238 (line in Coconut source)
        (1, "tsap", 3, {}),  #239 (line in Coconut source)
        (1, "tsap", 2, {"trent": 1, "smarty pants": 1}),  #240 (line in Coconut source)
        (2, "hat", 3, {"cat": 1}),  #241 (line in Coconut source)
        (2, "anthropology", 3, {"restaurant": 1, "smarty pants": 1}),  #242 (line in Coconut source)
        (2, "spot", 3, {}), (  #243 (line in Coconut source)
            2,  #245 (line in Coconut source)
            "spot",  #246 (line in Coconut source)
            2,  #247 (line in Coconut source)
            {"trent": 1, "restaurant": 1, "aunt": 1, "smarty pants": 1, "cat": 1}),  #248 (line in Coconut source)
        (2, "axiom", 3, {}),  #250 (line in Coconut source)
        (2, "axiom", 2, {"aunt": 1}),  #251 (line in Coconut source)
        (3, "moped", 2, {"polymorphic": 1}), (  #252 (line in Coconut source)
            6,  #254 (line in Coconut source)
            "ia",  #255 (line in Coconut source)
            3, {  #256 (line in Coconut source)
                "california": 1,  #258 (line in Coconut source)
                "district of columbia": 1,  #259 (line in Coconut source)
                "georgia": 1,  #260 (line in Coconut source)
                "pennsylvania": 1,  #261 (line in Coconut source)
                "virginia": 1,  #262 (line in Coconut source)
                "west virginia": 1}),  #263 (line in Coconut source)
        (6, "was", 3, {"arkansas": 1, "kansas": 1, "texas": 1, "washington": 2}),  #266 (line in Coconut source)
        (6, "ton", 3, {"oregon": 1, "washington": 2}),  #267 (line in Coconut source)
        (6, "ing", 3, {"indiana": 1, "washington": 1, "wyoming": 2}), (  #268 (line in Coconut source)
            6,  #270 (line in Coconut source)
            "land",  #271 (line in Coconut source)
            3, {  #272 (line in Coconut source)
                "maryland": 3,  #274 (line in Coconut source)
                "northern marianas islands": 2,  #275 (line in Coconut source)
                "rhode island": 3,  #276 (line in Coconut source)
                "virgin islands": 2}),  #277 (line in Coconut source)
        (6, "sas", 3, {"arkansas": 2, "kansas": 2, "texas": 1}),  #280 (line in Coconut source)
        (6, "sin", 3, {"wisconsin": 2}), (  #281 (line in Coconut source)
            6,  #283 (line in Coconut source)
            "new",  #284 (line in Coconut source)
            3, {  #285 (line in Coconut source)
                "nebraska": 1,  #287 (line in Coconut source)
                "nevada": 1,  #288 (line in Coconut source)
                "new hampshire": 2,  #289 (line in Coconut source)
                "new jersey": 2,  #290 (line in Coconut source)
                "new mexico": 2,  #291 (line in Coconut source)
                "new york": 2})])  #292 (line in Coconut source)
@_coconut_lazy_annotated  #297 (line in Coconut source)
def test_matches(number: int, text: str, size: int, expected: T.Dict[str, int]) -> None:  #297 (line in Coconut source)
    fuzzy = _SETS[number]  #298 (line in Coconut source)
    assert {  #299 (line in Coconut source)
        fuzzy.items[size][index].normalizedEntry: score  #300 (line in Coconut source)
        for index, score in matches(fuzzy, gramVector(text, size)).items()  #301 (line in Coconut source)
        } == expected  #302 (line in Coconut source)



def test_distance() -> None:  #305 (line in Coconut source)
    cases = [  #306 (line in Coconut source)
        ("hello", "yello", 0.8),  #307 (line in Coconut source)
        ("fellow", "yello", 0.6666666666666667),  #308 (line in Coconut source)
        ("fellow", "yellow", 0.8333333333333334),  #309 (line in Coconut source)
        ("propeller", "yellow", 0.33333333333333337),  #310 (line in Coconut source)
        ("propeller", "teller", 0.5555555555555556),  #311 (line in Coconut source)
        ("balloon", "spoon", 0.4285714285714286),  #312 (line in Coconut source)
        ("balloon", "electron", 0.25),  #313 (line in Coconut source)
        ("spectrum", "electron", 0.5),  #314 (line in Coconut source)
        ("spectrum", "techno", 0.25),  #315 (line in Coconut source)
        ("technology", "techno", 0.6),  #316 (line in Coconut source)
        ("technology", "logic", 0.19999999999999996),  #317 (line in Coconut source)
        ("toxic", "logic", 0.6),  #318 (line in Coconut source)
        ("sawa", "sawa", 1),  #319 (line in Coconut source)
        ("fez", "baz", 0.33333333333333337)]  #320 (line in Coconut source)
    assert [round(distance(a, b), 9) for a, b, _ in cases] == [  #322 (line in Coconut source)
        round(d, 9) for _, _, d in cases]  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_distance)  #305 (line in Coconut source)


def test_grams() -> None:  #327 (line in Coconut source)
    assert grams("charade", 2) == ["-c", "ch", "ha", "ar", "ra", "ad", "de", "e-"]  #328 (line in Coconut source)
    assert grams("charade", 3) == ["-ch", "cha", "har", "ara", "rad", "ade", "de-"]  #329 (line in Coconut source)
    assert [len(grams("charade", n)) for n in range(2, 7)] == [8, 7, 6, 5, 4]  #330 (line in Coconut source)
    assert grams("aFl1pP!.,nG FL0^ppy+", 2) == [  #331 (line in Coconut source)
        "-a",  #332 (line in Coconut source)
        "af",  #333 (line in Coconut source)
        "fl",  #334 (line in Coconut source)
        "l1",  #335 (line in Coconut source)
        "1p",  #336 (line in Coconut source)
        "pp",  #337 (line in Coconut source)
        "p,",  #338 (line in Coconut source)
        ",n",  #339 (line in Coconut source)
        "ng",  #340 (line in Coconut source)
        "g ",  #341 (line in Coconut source)
        " f",  #342 (line in Coconut source)
        "fl",  #343 (line in Coconut source)
        "l0",  #344 (line in Coconut source)
        "0p",  #345 (line in Coconut source)
        "pp",  #346 (line in Coconut source)
        "py",  #347 (line in Coconut source)
        "y-"]  #348 (line in Coconut source)
    assert gramVector("xxxxxxx", 4) == {"-xxx": 1, "xxxx": 4, "xxx-": 1}  #350 (line in Coconut source)
    assert gramVector("bananasananas", 3) == {  #351 (line in Coconut source)
        "-ba": 1, "ban": 1, "ana": 4, "nan": 2, "nas": 2, "asa": 1, "san": 1, "as-": 1}  #352 (line in Coconut source)
    assert (  #354 (line in Coconut source)
        gramVector("buffalo buffalo buffalo buffalo buffalo buffalo", 7)["buffalo"] == 6)  #355 (line in Coconut source)
    assert (isinstance)(raised(lambda: grams("anything", 1)), ValueError)  #357 (line in Coconut source)
    assert norm([2, 4, 3, 3, 3, 3, 2, 3, 2, 2, 2]) == 9  #358 (line in Coconut source)
    assert normalized("É, x_1!") == "é, x1"  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_grams)  #327 (line in Coconut source)


def test_adding() -> None:  #362 (line in Coconut source)
    changed, one = addToSet("aFl1pP!.,nG FL0^ppy+", defaultSet)  #363 (line in Coconut source)
    assert changed and one.exactSet == {"afl1pp!.,ng fl0^ppy+": "aFl1pP!.,nG FL0^ppy+"}  #364 (line in Coconut source)
    assert [one.matchDict.get(g) for g in ("-a", "fl", "pp", "xx")] == [  #365 (line in Coconut source)
        (GramInfo(0, 1),), (GramInfo(0, 2),), (GramInfo(0, 2),), None]  #366 (line in Coconut source)
    four = (_coconut_op_U3e_U2b_U3c)((_coconut_op_U3e_U2b_U3c)((_coconut_op_U3e_U2b_U3c)((_coconut_op_U3e_U2b_U3c)(defaultSet, "Trent"), "tent"), "restaurant"), "xRftAntnt,!tnRant")  #368 (line in Coconut source)
    assert [round(item.vectorMagnitude, 6) for item in four.items[2]] == [  #369 (line in Coconut source)
        2.44949, 2.236068, 3.316625, 5.196152]  #370 (line in Coconut source)
    assert set(four.matchDict["nt"]) == {  #372 (line in Coconut source)
        GramInfo(0, 1), GramInfo(1, 1), GramInfo(2, 1), GramInfo(3, 3)}  #373 (line in Coconut source)
    # adding many at once is the same as one at a time, up to the order in matchDict:
    names = [*_DETECTIVES, "NERO WOLFE", "nancy drew"]  #376 (line in Coconut source)
    many, single = (  #377 (line in Coconut source)
        fromList(names), reduce(lambda fuzzy, text: (_coconut_op_U3e_U2b_U3c)(fuzzy, text), names, defaultSet))  #378 (line in Coconut source)
    assert (many.exactSet, many.items) == (single.exactSet, single.items)  #380 (line in Coconut source)
    assert {g: set(infos) for g, infos in many.matchDict.items()} == {  #381 (line in Coconut source)
        g: set(infos) for g, infos in single.matchDict.items()}  #382 (line in Coconut source)
    assert values(many) == _DETECTIVES and size(many) == 11  #384 (line in Coconut source)
    assert isEmpty(defaultSet) and not isEmpty(many)  #385 (line in Coconut source)
    assert addToSet("nero wolfe", many) == (False, many)  #386 (line in Coconut source)
    assert addManyToSet(["x", "X", "Nero Wolfe", "y"], many)[0] == ["x", "y"]  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_adding)  #362 (line in Coconut source)


def test_scores() -> None:  #390 (line in Coconut source)
    detectives = fromList(_DETECTIVES)  #391 (line in Coconut source)
    assert _about(getMatches(detectives, "Gumshoe", 0, 2)) == _about([  #392 (line in Coconut source)
            (0.2142857142857143, "Philip Marlowe"),  #394 (line in Coconut source)
            (0.2, "Sherlock Holmes"),  #395 (line in Coconut source)
            (0.2, "Nero Wolfe"),  #396 (line in Coconut source)
            (0.18181818181818177, "Bruce Wayne"), (0.18181818181818177, "Jane Marple"),  #397 (line in Coconut source)
            (0.07692307692307687, "Frank Columbo")])  #398 (line in Coconut source)
    by_grams = addMany(_DETECTIVES, emptySet(2, 3, False))  #401 (line in Coconut source)
    assert _about(getMatches(by_grams, "Gumshoe", 0, 2)) == _about([  #402 (line in Coconut source)
            (0.17677669529663687, "Sherlock Holmes"),  #404 (line in Coconut source)
            (0.10660035817780521, "Nero Wolfe"),  #405 (line in Coconut source)
            (0.10206207261596574, "Bruce Wayne"), (0.10206207261596574, "Jane Marple"),  #406 (line in Coconut source)
            (0.0944911182523068, "Frank Columbo"),  #407 (line in Coconut source)
            (0.09128709291752767, "Philip Marlowe")])  #408 (line in Coconut source)
    assert (  #411 (line in Coconut source)
        len(  #412 (line in Coconut source)
            findMin(  #413 (line in Coconut source)
                0.72,  #414 (line in Coconut source)
                "Joe Dombrowski", (_coconut_op_U3e_U2b_U3c)(  #415 (line in Coconut source)
                fromList(["John Smith",] * 133), "Joseph Dombrowski")))  #416 (line in Coconut source)
        == 1)  #419 (line in Coconut source)
    assert (  #421 (line in Coconut source)
        findOneMin(0.99, "nero wolf", detectives)  #422 (line in Coconut source)
        == nothing  #423 (line in Coconut source)
        == closestMatchMin(0.99, "nero wolf", detectives))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scores)  #390 (line in Coconut source)


def test_monad() -> None:  #428 (line in Coconut source)
    @do  #429 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"FuzzySearch": lambda: not TYPE_CHECKING and FuzzySearch, "T": lambda: not TYPE_CHECKING and T})  #430 (line in Coconut source)
    async def search() -> FuzzySearch[T.Any]:  #430 (line in Coconut source)
        await add_("Jamaica")  #431 (line in Coconut source)
        again = await addM("JAMAICA")  #432 (line in Coconut source)
        new = await addManyM(["Japan", "Jordan", "japan"])  #433 (line in Coconut source)
        found = await closestMatchM("jamica")  #434 (line in Coconut source)
        return pure((again, new, found))  #435 (line in Coconut source)


    assert runDefaultFuzzySearch(search()) == (  #437 (line in Coconut source)
        False,  #438 (line in Coconut source)
        ["Japan", "Jordan"],  #439 (line in Coconut source)
        Just("Jamaica"))  #440 (line in Coconut source)

    @do  #443 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"FuzzySearchT": lambda: not TYPE_CHECKING and FuzzySearchT, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #444 (line in Coconut source)
    async def asking() -> FuzzySearchT[IO, T.Any]:  #444 (line in Coconut source)
        empty = await isEmptyM  #445 (line in Coconut source)
        await addMany_(["Nevada", "Nebraska"])  #446 (line in Coconut source)
        text = await liftIO((asTypeOf)(pure("nevda"), putStr("")))  #447 (line in Coconut source)
        everything = (  #448 (line in Coconut source)
            await findM(text), await findMinM(0.99, text), await findOneM(text),  #449 (line in Coconut source)
            await findOneMinM(0.99, text), await closestMatchMinM(0.99, text),  #450 (line in Coconut source)
            await sizeM, await valuesM)  #451 (line in Coconut source)
        return pure((empty, everything))  #453 (line in Coconut source)


    empty, (found, *none, how_many, all_values) = unIO(runDefaultFuzzySearchT(asking()))  #455 (line in Coconut source)
    assert (  #456 (line in Coconut source)
        empty  #457 (line in Coconut source)
        and found[0][1] == "Nevada"  #458 (line in Coconut source)
        and (how_many, all_values) == (2, ["Nevada", "Nebraska"]))  #459 (line in Coconut source)
    assert none == [[], Just(found[0]), nothing, nothing]  #461 (line in Coconut source)
    assert unIO(runFuzzySearchT(asking(), 2, 2, False))[1][-2] == 2  #462 (line in Coconut source)
    assert runFuzzySearch(sizeM, 2, 3, False) == 0  #463 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monad)  #428 (line in Coconut source)
