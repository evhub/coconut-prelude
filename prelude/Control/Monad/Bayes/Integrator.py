#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaa1ad1f0

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Control/Monad/Bayes/Integrator.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Bayes.Integrator: means and probabilities of a model by
numerical integration over everything it draws.

    variance(normal(0, 2))                  # 4.0000...
    cdf(normal(0, 1), 1.96)                 # 0.975...
    expectation(normalize(model))           # with factors

It's precise, but slow for a model with more than a few draws, since each one
is another integral inside of the last one's.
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



import math as _math  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.Control.Monad.Bayes.Class import score  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import uniformD  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import At  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Choice  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Count  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Done  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Draw  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Lift  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Measure  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Random  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Score  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Step  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import outcomes  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import resume  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import start  #17 (line in Coconut source)
from prelude.Numeric.Integration.TanhSinh import relative  #32 (line in Coconut source)
from prelude.Numeric.Integration.TanhSinh import trap  #32 (line in Coconut source)
from prelude.Statistics.Distribution import quantile  #33 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    Integrator = _coconut.TypeAliasType("Integrator", 'Measure[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    Integrator = _coconut_type_alias('Integrator', 'Measure[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #35 (line in Coconut source)


#: how good each integral should be, as a part of it
_precision = 1e-10  #38 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def runIntegrator(func: _coconut.typing.Callable[[_coconut_typevar_A_1], float], m: Measure[_coconut_typevar_A_1]) -> float:  #41 (line in Coconut source)
    """
    runIntegrator :: (a -> Double) -> Integrator a -> Double
    -- the integral of a function of a model's result (which, for a model
    --  without factors, is its mean)
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(_integral)(func, start(m), 1.0)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIntegrator)  #41 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _integral(func: _coconut.typing.Callable[[T.Any], float], step: Step, weight: float) -> float:  #50 (line in Coconut source)
    while True:  #50 (line in Coconut source)
        _coconut_case_match_to_0 = step  #51 (line in Coconut source)
        if not TYPE_CHECKING:  #52 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #52 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #52 (line in Coconut source)
        if TYPE_CHECKING:  #52 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #52 (line in Coconut source)
        _coconut_case_match_check_0 = True  #52 (line in Coconut source)
        if _coconut_case_match_check_0 and not (weight == 0):  #52 (line in Coconut source)
            _coconut_case_match_check_0 = False  #52 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                assert weight == 0  #52 (line in Coconut source)
            return 0.0  #53 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #54 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #54 (line in Coconut source)
                x = _coconut.unmatched  #54 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #54 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Done, 'Done', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #54 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #54 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_case_match_check_0:  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #54 (line in Coconut source)
                return weight * func(x)  #55 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #56 (line in Coconut source)
            if not TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))  #56 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #56 (line in Coconut source)
                if TYPE_CHECKING:  #56 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #56 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut.unmatched  #56 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut.unmatched  #56 (line in Coconut source)
                    w = _coconut.unmatched  #56 (line in Coconut source)
                    conts = _coconut.unmatched  #56 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))):  #56 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #56 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0[0]  #56 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_0[1]  #56 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Score if TYPE_CHECKING or _coconut_type(Score) is _coconut_type else _coconut_checkable(Score)):  #56 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Score, 'Score', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #56 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_match_temp_3[0]  #56 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_case_match_check_0:  #56 (line in Coconut source)
                    w = _coconut_match_set_name_w  #56 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #56 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #56 (line in Coconut source)
                try:  #57 (line in Coconut source)
                    _coconut_tre_check_0 = _integral is _coconut_recursive_func_0  #57 (line in Coconut source)
                except _coconut.NameError:  #57 (line in Coconut source)
                    _coconut_tre_check_0 = False  #57 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #57 (line in Coconut source)
                    (func, step, weight,) = (func, resume((), conts), weight * float(w),)  #57 (line in Coconut source)
                    continue  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    return _coconut_tail_call_of(_integral)(func, resume((), conts), weight * float(w))  #57 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #58 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #58 (line in Coconut source)
                if TYPE_CHECKING:  #58 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #58 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut.unmatched  #58 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut.unmatched  #58 (line in Coconut source)
                    instruction = _coconut.unmatched  #58 (line in Coconut source)
                    conts = _coconut.unmatched  #58 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))):  #58 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_4[0]  #58 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_4[1]  #58 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #58 (line in Coconut source)
                if _coconut_case_match_check_0:  #58 (line in Coconut source)
                    instruction = _coconut_match_set_name_instruction  #58 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #58 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #58 (line in Coconut source)
                return weight * _over(  #59 (line in Coconut source)
                    instruction, lambda x: _integral(func, resume(x, conts), 1.0))  #60 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Done, 1)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(At, 2)[0] or At):  #51 (line in Coconut source)
                    _coconut.match_already_handled()  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #51 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #51 (line in Coconut source)
                assert not _coconut.isinstance(step, (_coconut.unhandled_data_type(Done, 1)[0] or Done, _coconut.unhandled_data_type(At, 2)[0] or At))  #51 (line in Coconut source)
        return None  #50 (line in Coconut source)
_coconut_recursive_func_0 = _integral  #50 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integral)  #50 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def _over(instruction: T.Any, func: _coconut.typing.Callable[[T.Any], float]) -> float:  #64 (line in Coconut source)
        """The integral of a function of what's drawn."""  #64 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #64 (line in Coconut source)
            if _coconut.isinstance(instruction, _coconut.unhandled_data_type(Random, 0)[0] or Random) or _coconut.isinstance(instruction, _coconut.unhandled_data_type(Choice, 2)[0] or Choice) or _coconut.isinstance(instruction, _coconut.unhandled_data_type(Count, 1)[0] or Count) or _coconut.isinstance(instruction, _coconut.unhandled_data_type(Draw, 1)[0] or Draw) or _coconut.isinstance(instruction, _coconut.unhandled_data_type(Lift, 1)[0] or Lift):  #64 (line in Coconut source)
                pass  #64 (line in Coconut source)
            else:  #64 (line in Coconut source)
                _coconut.match_must_be_total(instruction)  #64 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Random, 'Random', 0)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Choice, 'Choice', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Count, 'Count', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Draw, 'Draw', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Lift, 'Lift', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Lift, 'Lift', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Random, _coconut.typing.cast(Random, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #67 (line in Coconut source)
        if _coconut.is_instance(instruction, _coconut_case_instance_0):  #67 (line in Coconut source)
            return relative(_precision, trap(func, 0, 1)).result  #67 (line in Coconut source)
        if _coconut.isinstance(instruction, Choice):  #68 (line in Coconut source)
            values = _coconut.data_fields_tuple(_coconut.fields_of(Choice)(instruction))[0]  #68 (line in Coconut source)
            ps = _coconut.data_fields_tuple(_coconut.fields_of(Choice)(instruction))[1]  #68 (line in Coconut source)
            return _math.fsum(  #68 (line in Coconut source)
                (p * func(x) for x, p in zip(values, ps) if p))  #69 (line in Coconut source)
        if _coconut.isinstance(instruction, Count):  #71 (line in Coconut source)
            _coconut_case_dist_0 = _coconut.data_fields_tuple(_coconut.fields_of(Count)(instruction))[0]  #71 (line in Coconut source)
            return _math.fsum((p * func(x) for x, p in outcomes(_coconut_case_dist_0)))  #71 (line in Coconut source)
        if _coconut.isinstance(instruction, Draw):  #72 (line in Coconut source)
            _coconut_case_dist_1 = _coconut.data_fields_tuple(_coconut.fields_of(Draw)(instruction))[0]  #72 (line in Coconut source)
            return relative(  #72 (line in Coconut source)
                _precision, trap(lambda u: func(quantile(_coconut_case_dist_1, u)), 0, 1)  #73 (line in Coconut source)
                ).result  #74 (line in Coconut source)
        _coconut_case_item_0 = instruction  #75 (line in Coconut source)
        if _coconut.bool():  #75 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Lift)  #75 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(Lift)(_coconut_case_item_0))[0]  #75 (line in Coconut source)
            if (isinstance)(m, Measure):  #75 (line in Coconut source)
                return runIntegrator(func, m)  #75 (line in Coconut source)
        if _coconut.isinstance(instruction, Lift):  #76 (line in Coconut source)
            raise ValueError("a model that does IO can't be integrated")  #77 (line in Coconut source)


        raise _coconut.NotImplementedError  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('1 instruction, func', {"instruction": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], float]', "return": 'float'})  #64 (line in Coconut source)
    def _over(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """The integral of a function of what's drawn."""  #64 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
        if not TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_sentinel  #64 (line in Coconut source)
        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #67 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Random if TYPE_CHECKING or _coconut_type(Random) is _coconut_type else _coconut_checkable(Random)):  #67 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Random, 'Random', 0)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_7  #67 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #67 (line in Coconut source)
                        _coconut_match_check_0 = None  #67 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Random, 'Random', 0, ())  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                func = _coconut_match_set_name_func  #67 (line in Coconut source)

                return relative(_precision, trap(func, 0, 1)).result  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #68 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Choice if TYPE_CHECKING or _coconut_type(Choice) is _coconut_type else _coconut_checkable(Choice)):  #68 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Choice, 'Choice', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_10  #68 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_values = _coconut_match_temp_11[0]  #68 (line in Coconut source)
                        _coconut_match_set_name_ps = _coconut_match_temp_11[1]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #68 (line in Coconut source)
                        _coconut_match_check_0 = None  #68 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Choice, 'Choice', 2, ())  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                values = _coconut_match_set_name_values  #68 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #68 (line in Coconut source)
                func = _coconut_match_set_name_func  #68 (line in Coconut source)

                return _coconut_tail_call_of(_math.fsum)(  #68 (line in Coconut source)
                    (p * func(x) for x, p in zip(values, ps) if p))  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #71 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Count if TYPE_CHECKING or _coconut_type(Count) is _coconut_type else _coconut_checkable(Count)):  #71 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Count, 'Count', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_13  #71 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_dist = _coconut_match_temp_14[0]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_0 = True  #71 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #71 (line in Coconut source)
                        _coconut_match_check_0 = None  #71 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, Count, 'Count', 1, ())  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                dist = _coconut_match_set_name_dist  #71 (line in Coconut source)
                func = _coconut_match_set_name_func  #71 (line in Coconut source)

                return _coconut_tail_call_of(_math.fsum)((p * func(x) for x, p in outcomes(dist)))  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #72 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Draw if TYPE_CHECKING or _coconut_type(Draw) is _coconut_type else _coconut_checkable(Draw)):  #72 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Draw, 'Draw', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_16  #72 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_dist = _coconut_match_temp_17[0]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #72 (line in Coconut source)
                        _coconut_match_check_0 = None  #72 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, Draw, 'Draw', 1, ())  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                dist = _coconut_match_set_name_dist  #72 (line in Coconut source)
                func = _coconut_match_set_name_func  #72 (line in Coconut source)

                return relative(  #72 (line in Coconut source)
                    _precision, trap(lambda u: func(quantile(dist, u)), 0, 1)  #73 (line in Coconut source)
                    ).result  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Lift if TYPE_CHECKING or _coconut_type(Lift) is _coconut_type else _coconut_checkable(Lift)):  #75 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_18, Lift, 'Lift', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_19  #75 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_5[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #75 (line in Coconut source)
                        _coconut_match_check_0 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, Lift, 'Lift', 1, ())  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                m = _coconut_match_set_name_m  #75 (line in Coconut source)
                func = _coconut_match_set_name_func  #75 (line in Coconut source)
                if (isinstance)(m, Measure):  #75 (line in Coconut source)

                    return _coconut_tail_call_of(runIntegrator)(func, m)  #75 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut_match_check_0 = False  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 2:  #76 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #76 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_match_temp_20 or _coconut.isinstance(_coconut_match_temp_20, Lift if TYPE_CHECKING or _coconut_type(Lift) is _coconut_type else _coconut_checkable(Lift))):  #76 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Lift, 'Lift', 1) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_match_temp_20 else _coconut_match_temp_20  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #76 (line in Coconut source)
                        _coconut_match_check_0 = None  #76 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, Lift, 'Lift', 1, ())  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)

                raise ValueError("a model that does IO can't be integrated")  #77 (line in Coconut source)



        if not _coconut_match_check_0:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _over', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #64 (line in Coconut source)




@_coconut_tco  #80 (line in Coconut source)
def expectation(m: Measure[float]) -> float:  #80 (line in Coconut source)
    """
    expectation :: Integrator Double -> Double
    -- the mean
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(runIntegrator)(ident, m)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectation)  #80 (line in Coconut source)


def variance(m: Measure[float]) -> float:  #88 (line in Coconut source)
    """
    variance :: Integrator Double -> Double
    """  #91 (line in Coconut source)
    return runIntegrator((_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())), m) - expectation(m)**2  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variance)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def momentGeneratingFunction(m: Measure[float], t: float) -> float:  #95 (line in Coconut source)
    """
    momentGeneratingFunction :: Integrator Double -> Double -> Double
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(runIntegrator)(lambda x: _math.exp(t * x), m)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(momentGeneratingFunction)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def cumulantGeneratingFunction(m: Measure[float], t: float) -> float:  #102 (line in Coconut source)
    """
    cumulantGeneratingFunction :: Integrator Double -> Double -> Double
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_math.log)(momentGeneratingFunction(m, t))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cumulantGeneratingFunction)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def volume(m: Measure[T.Any]) -> float:  #109 (line in Coconut source)
    """
    volume :: Integrator Double -> Double
    -- what all of the weight is, which is 1 for a model without factors
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(runIntegrator)(const(1.0), m)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(volume)  #109 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def normalize(m: Measure[_coconut_typevar_A_2]) -> Measure[_coconut_typevar_A_2]:  #117 (line in Coconut source)
    """
    normalize :: WeightedT Integrator a -> Integrator a
    -- a model with factors, whose weight is 1 altogether
    """  #121 (line in Coconut source)
    total = volume(m)  #122 (line in Coconut source)
    return _coconut_tail_call_of(score(1 / total).__bind__)(lambda _: m)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalize)  #117 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def cdf(m: Measure[float], x: float) -> float:  #126 (line in Coconut source)
    """
    cdf :: Integrator Double -> Double -> Double
    -- the probability of being no more than this
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(runIntegrator)(lambda y: float(y <= x), m)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cdf)  #126 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def probability(ends: (_coconut.typing.Tuple[T.Any, T.Any]), m: Measure[T.Any]) -> float:  #134 (line in Coconut source)
    """
    probability :: Ord a => (a, a) -> Integrator a -> Double
    -- the probability of being from one value up to, but not at, another
    """  #138 (line in Coconut source)
    low, high = ends  #139 (line in Coconut source)
    return _coconut_tail_call_of(runIntegrator)(lambda x: float(low <= x < high), m)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(probability)  #134 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #143 (line in Coconut source)

def enumeratorWith(values: _coconut.typing.Iterable[_coconut_typevar_A_3], m: Measure[_coconut_typevar_A_3]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_3, float])]:  #143 (line in Coconut source)
    """
    enumeratorWith :: Ord a => Set a -> Integrator a -> [(a, Double)]
    -- the probability of each of these
    """  #147 (line in Coconut source)
    return [  #148 (line in Coconut source)
        (value, runIntegrator(lambda x: float(x == value), m))  #149 (line in Coconut source)
        for value in sorted(T.cast(T.Set[T.Any], set(values)))]  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumeratorWith)  #143 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #154 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def empirical(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> Measure[_coconut_typevar_A_4]:  #154 (line in Coconut source)
    """
    empirical :: Foldable f => f a -> Integrator a
    -- a model of what's in a sample
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(uniformD)(xs)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empirical)  #154 (line in Coconut source)


def histogram(n: int, size: float, m: Measure[float]) -> T.List[(_coconut.typing.Tuple[float, float])]:  #162 (line in Coconut source)
    """
    histogram :: Int -> a -> WeightedT Integrator a -> [(a, Double)]
    -- the probability of each of n ranges around 0 of some size, by their starts
    """  #166 (line in Coconut source)
    fair = normalize(m)  #167 (line in Coconut source)
    return [  #168 (line in Coconut source)
        (low, probability((low, low + size), fair))  #169 (line in Coconut source)
        for i in range(1, n + 1)  #170 (line in Coconut source)
        for low in ((i - n / 2) * size,)]  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histogram)  #162 (line in Coconut source)


def plotCdf(  #175 (line in Coconut source)
    n: int,  #176 (line in Coconut source)
    size: float,  #177 (line in Coconut source)
    middle: float,  #178 (line in Coconut source)
    m: Measure[float]  #179 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[float, float])]:  #180 (line in Coconut source)
    """
    plotCdf :: Int -> Double -> Double -> Integrator Double -> [(Double, Double)]
    -- the cdf at n places around a number
    """  #184 (line in Coconut source)
    return [(x, cdf(m, x)) for i in range(1, n + 1) for x in ((i - n / 2) * size + middle,)]  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotCdf)  #175 (line in Coconut source)


__all__ = [  #188 (line in Coconut source)
    "Integrator",  #189 (line in Coconut source)
    "runIntegrator",  #190 (line in Coconut source)
    "expectation",  #191 (line in Coconut source)
    "variance",  #192 (line in Coconut source)
    "momentGeneratingFunction",  #193 (line in Coconut source)
    "cumulantGeneratingFunction",  #194 (line in Coconut source)
    "volume",  #195 (line in Coconut source)
    "normalize",  #196 (line in Coconut source)
    "cdf",  #197 (line in Coconut source)
    "probability",  #198 (line in Coconut source)
    "enumeratorWith",  #199 (line in Coconut source)
    "empirical",  #200 (line in Coconut source)
    "histogram",  #201 (line in Coconut source)
    "plotCdf"]  #202 (line in Coconut source)
