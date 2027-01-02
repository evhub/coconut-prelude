#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd202bcf0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Control/Monad/Bayes/Weighted.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Bayes.Weighted: a model's results with their weights, which are
the products of its factors.

    unIO(sampler(replicateM(1000, runWeightedT(model))))    # importance sampling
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.Control.Monad.Bayes.Internal import At  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Done  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Lift  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Measure  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Score  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Step  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import again  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import resume  #10 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import start  #10 (line in Coconut source)
from prelude.Numeric.Log import Log  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)

@_coconut_tco  #28 (line in Coconut source)
def runWeightedT(m: Measure[_coconut_typevar_A_0]) -> Measure[(_coconut.typing.Tuple[_coconut_typevar_A_0, Log])]:  #24 (line in Coconut source)
    """
    runWeightedT :: WeightedT m a -> m (a, Log Double)
    -- a model without factors, which gives the result with its weight
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(_weighted)(Log(0.0), start(m))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWeightedT)  #24 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _weighted(weight: Log, step: Step) -> Measure[T.Any]:  #32 (line in Coconut source)
    while True:  #32 (line in Coconut source)
        _coconut_case_match_to_0 = step  #33 (line in Coconut source)
        if not TYPE_CHECKING:  #34 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #34 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
        if TYPE_CHECKING:  #34 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #34 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #34 (line in Coconut source)
            x = _coconut.unmatched  #34 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #34 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Done, 'Done', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #34 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #34 (line in Coconut source)
                _coconut_case_match_check_0 = True  #34 (line in Coconut source)
        if _coconut_case_match_check_0:  #34 (line in Coconut source)
            x = _coconut_match_set_name_x  #34 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #34 (line in Coconut source)
            return _coconut_tail_call_of(Measure.__pure__)((x, weight))  #35 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #36 (line in Coconut source)
            if not TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))  #36 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #36 (line in Coconut source)
                if TYPE_CHECKING:  #36 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #36 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut.unmatched  #36 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut.unmatched  #36 (line in Coconut source)
                    w = _coconut.unmatched  #36 (line in Coconut source)
                    conts = _coconut.unmatched  #36 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))):  #36 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2)  # type: _coconut_matched_fields  #36 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #36 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0[0]  #36 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_0[1]  #36 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Score if TYPE_CHECKING or _coconut_type(Score) is _coconut_type else _coconut_checkable(Score)):  #36 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Score, 'Score', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #36 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_match_temp_3[0]  #36 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_case_match_check_0:  #36 (line in Coconut source)
                    w = _coconut_match_set_name_w  #36 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #36 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #36 (line in Coconut source)
                try:  #37 (line in Coconut source)
                    _coconut_tre_check_0 = _weighted is _coconut_recursive_func_0  #37 (line in Coconut source)
                except _coconut.NameError:  #37 (line in Coconut source)
                    _coconut_tre_check_0 = False  #37 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #37 (line in Coconut source)
                    (weight, step,) = (weight * w, resume((), conts),)  #37 (line in Coconut source)
                    continue  #37 (line in Coconut source)
                else:  #37 (line in Coconut source)
                    return _coconut_tail_call_of(_weighted)(weight * w, resume((), conts))  #37 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #38 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #38 (line in Coconut source)
                if TYPE_CHECKING:  #38 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #38 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut.unmatched  #38 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut.unmatched  #38 (line in Coconut source)
                    instruction = _coconut.unmatched  #38 (line in Coconut source)
                    conts = _coconut.unmatched  #38 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))):  #38 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #38 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #38 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_4[0]  #38 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_4[1]  #38 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_case_match_check_0:  #38 (line in Coconut source)
                    instruction = _coconut_match_set_name_instruction  #38 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #38 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #38 (line in Coconut source)
                return _coconut_tail_call_of(again)(instruction, conts, _coconut_partial(_weighted, weight))  #39 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #33 (line in Coconut source)
            if TYPE_CHECKING:  #33 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #33 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Done, 1)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(At, 2)[0] or At):  #33 (line in Coconut source)
                    _coconut.match_already_handled()  #33 (line in Coconut source)
                else:  #33 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #33 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #33 (line in Coconut source)
                assert not _coconut.isinstance(step, (_coconut.unhandled_data_type(Done, 1)[0] or Done, _coconut.unhandled_data_type(At, 2)[0] or At))  #33 (line in Coconut source)
        return None  #32 (line in Coconut source)
_coconut_recursive_func_0 = _weighted  #32 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_weighted)  #32 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #42 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def weightedT(m: Measure[(_coconut.typing.Tuple[_coconut_typevar_A_1, Log])]) -> Measure[_coconut_typevar_A_1]:  #42 (line in Coconut source)
    """
    weightedT :: Monad m => m (a, Log Double) -> WeightedT m a
    -- a model from its results and their weights
    """  #46 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Measure(Score(w)).__bind__(lambda _: Measure.__pure__(x))) for [x, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        @_coconut_tco  #47 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #47 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #47 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #47 (line in Coconut source)
                x = _coconut.unmatched  #47 (line in Coconut source)
                w = _coconut.unmatched  #47 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, w))', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #47 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, w))', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #47 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_5[1]  #47 (line in Coconut source)
            if _coconut_match_kwargs:  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, w))', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
            x = _coconut_match_set_name_x  #47 (line in Coconut source)
            w = _coconut_match_set_name_w  #47 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #47 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #47 (line in Coconut source)
            return _coconut_tail_call_of(Measure(Score(w)).__bind__)(lambda _: Measure.__pure__(x))  #47 (line in Coconut source)

    return _coconut_tail_call_of(m.__bind__)((((lambda _coconut_lambda_arg_0: ([(Measure(Score(w)).__bind__(lambda _: Measure.__pure__(x))) for [x, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weightedT)  #42 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def unweighted(m: Measure[_coconut_typevar_A_2]) -> Measure[_coconut_typevar_A_2]:  #50 (line in Coconut source)
    """
    unweighted :: Functor m => WeightedT m a -> m a
    -- a model without its factors
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(runWeightedT(m).__fmap__)(_coconut.operator.itemgetter((0)))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unweighted)  #50 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def extractWeight(m: Measure[T.Any]) -> Measure[Log]:  #58 (line in Coconut source)
    """
    extractWeight :: Functor m => WeightedT m a -> m (Log Double)
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(runWeightedT(m).__fmap__)(_coconut.operator.itemgetter((1)))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractWeight)  #58 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def applyWeight(m: Measure[_coconut_typevar_A_3]) -> Measure[_coconut_typevar_A_3]:  #65 (line in Coconut source)
    """
    applyWeight :: MonadFactor m => WeightedT m a -> m a
    -- a model whose factors are all multiplied at the end
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(weightedT)(runWeightedT(m))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyWeight)  #65 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def untraced(m: Measure[_coconut_typevar_A_4]) -> Measure[_coconut_typevar_A_4]:  #73 (line in Coconut source)
    """
    A model whose draws are lifted, so that Traced doesn't try others in
    their place, though it knows its factors.
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(_untraced)(start(m))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untraced)  #73 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _untraced(step: Step) -> Measure[T.Any]:  #81 (line in Coconut source)
    _coconut_case_match_to_1 = step  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_sentinel  #83 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #83 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #83 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #83 (line in Coconut source)
        x = _coconut.unmatched  #83 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #83 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Done, 'Done', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #83 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #83 (line in Coconut source)
            _coconut_case_match_check_1 = True  #83 (line in Coconut source)
    if _coconut_case_match_check_1:  #83 (line in Coconut source)
        x = _coconut_match_set_name_x  #83 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #83 (line in Coconut source)
        return _coconut_tail_call_of(Measure.__pure__)(x)  #84 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #85 (line in Coconut source)
        if not TYPE_CHECKING:  #85 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_1, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))  #85 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #85 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut.unmatched  #85 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut.unmatched  #85 (line in Coconut source)
                _coconut_match_temp_8 = _coconut.unmatched  #85 (line in Coconut source)
                instruction = _coconut.unmatched  #85 (line in Coconut source)
                conts = _coconut.unmatched  #85 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))):  #85 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, At, 'At', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #85 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut_match_temp_6[0]  #85 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6[0]  #85 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_6[1]  #85 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_case_match_check_1:  #85 (line in Coconut source)
                _coconut_case_match_check_1 = False  #85 (line in Coconut source)
                if not _coconut_case_match_check_1:  #85 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Score if TYPE_CHECKING or _coconut_type(Score) is _coconut_type else _coconut_checkable(Score)):  #85 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Score, 'Score', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #85 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #85 (line in Coconut source)

                if not _coconut_case_match_check_1:  #85 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8  #85 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Lift if TYPE_CHECKING or _coconut_type(Lift) is _coconut_type else _coconut_checkable(Lift)):  #85 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Lift, 'Lift', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #85 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #85 (line in Coconut source)

            if _coconut_case_match_check_1:  #85 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #85 (line in Coconut source)
                conts = _coconut_match_set_name_conts  #85 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                assert (_coconut.isinstance(instruction, (Score, Lift)))  #85 (line in Coconut source)
            return _coconut_tail_call_of(again)(instruction, conts, _untraced)  #86 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #87 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #87 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut.unmatched  #87 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut.unmatched  #87 (line in Coconut source)
                instruction = _coconut.unmatched  #87 (line in Coconut source)
                conts = _coconut.unmatched  #87 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))):  #87 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, At, 'At', 2) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #87 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #87 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut_match_temp_12[0]  #87 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_12[1]  #87 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_case_match_check_1:  #87 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #87 (line in Coconut source)
                conts = _coconut_match_set_name_conts  #87 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #87 (line in Coconut source)
            return _coconut_tail_call_of(again)(Lift(Measure(instruction)), conts, _untraced)  #88 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #82 (line in Coconut source)
        if TYPE_CHECKING:  #82 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #82 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Done, 1)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(At, 2)[0] or At):  #82 (line in Coconut source)
                _coconut.match_already_handled()  #82 (line in Coconut source)
            else:  #82 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #82 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #82 (line in Coconut source)
            assert not _coconut.isinstance(step, (_coconut.unhandled_data_type(Done, 1)[0] or Done, _coconut.unhandled_data_type(At, 2)[0] or At))  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_untraced)  #81 (line in Coconut source)


__all__ = [  #91 (line in Coconut source)
    "runWeightedT",  #92 (line in Coconut source)
    "weightedT",  #93 (line in Coconut source)
    "unweighted",  #94 (line in Coconut source)
    "extractWeight",  #95 (line in Coconut source)
    "applyWeight",  #96 (line in Coconut source)
    "untraced"]  #97 (line in Coconut source)
