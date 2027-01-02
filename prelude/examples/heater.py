#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x27084aa4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/heater.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A heater's monitor, as streams of values (Copilot): it reads a sensor once a second, and calls a
function when the heater should be turned on or off, or when the sensor seems to be broken. The
same description is tried out here, proved to do what it should, and turned into C for
the heater.

    python -m prelude.examples.heater run 90 100 110 121 125 90 90 90 90
    python -m prelude.examples.heater prove
    python -m prelude.examples.heater compile build

The last one writes build/heater.c and two headers. The program for the heater sets the variable
sensor, calls step() once a second, and defines turn_on, turn_off, and broken.
"""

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



import sys  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude import bind  #18 (line in Coconut source)
from prelude import IO  #18 (line in Coconut source)
from prelude import mapM_  #18 (line in Coconut source)
from prelude import pure  #18 (line in Coconut source)
from prelude import putStr  #18 (line in Coconut source)
from prelude import putStrLn  #18 (line in Coconut source)
from prelude import unIO  #18 (line in Coconut source)
from prelude.base.do_notation import do  #19 (line in Coconut source)
from prelude.Copilot.Compile.C99 import compileWith  #20 (line in Coconut source)
from prelude.Copilot.Compile.C99 import CSettings  #20 (line in Coconut source)
from prelude.Copilot.Interpret import interpret  #21 (line in Coconut source)
from prelude.Copilot.Interpret import Table  #21 (line in Coconut source)
from prelude.Copilot.Language import reify  #22 (line in Coconut source)
from prelude.Copilot.Language import Spec  #22 (line in Coconut source)
from prelude.Copilot.Language import Stream  #22 (line in Coconut source)
from prelude.Copilot.Theorem import InvalidCex  #23 (line in Coconut source)
from prelude.Copilot.Theorem import proveWithCounterExample  #23 (line in Coconut source)
from prelude.Copilot.Theorem import SatResultCex  #23 (line in Coconut source)
from prelude.Copilot.Theorem import UnknownCex  #23 (line in Coconut source)
from prelude.Copilot.Theorem import ValidCex  #23 (line in Coconut source)
from prelude.Ersatz.Solver import cdcl  #26 (line in Coconut source)
from prelude.Language.Copilot import arg  #27 (line in Coconut source)
from prelude.Language.Copilot import externW8  #27 (line in Coconut source)
from prelude.Language.Copilot import forAll  #27 (line in Coconut source)
from prelude.Language.Copilot import mux  #27 (line in Coconut source)
from prelude.Language.Copilot import not_  #27 (line in Coconut source)
from prelude.Language.Copilot import prop  #27 (line in Coconut source)
from prelude.Language.Copilot import trigger  #27 (line in Coconut source)
from prelude.Language.Copilot import unsafeCast  #27 (line in Coconut source)
from prelude.Language.Copilot import Word8  #27 (line in Coconut source)
from prelude.Language.Copilot import _coconut_op_U2b_U2b  #27 (line in Coconut source)
from prelude.Language.Copilot import _coconut_op_U26_U26  #27 (line in Coconut source)
from prelude.Language.Copilot import _coconut_op_U3d_U3d_U3e  #27 (line in Coconut source)


PATIENCE = 3  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def monitor(samples: _coconut.typing.Optional[_coconut.typing.Sequence[int]]=None) -> Spec:  #46 (line in Coconut source)
    """The monitor, for what the sensor says in C, or for these samples."""  #47 (line in Coconut source)
    sensor = externW8("sensor", None if samples is None else [Word8(x) for x in samples])  #48 (line in Coconut source)
    # (0 is -50 degrees for this sensor, and 255 is 100 degrees)
    celsius = unsafeCast(float, sensor) * (150 / 255) - 50  #50 (line in Coconut source)
    cold, hot = celsius < 18, celsius > 21  #51 (line in Coconut source)

    wasOn: Stream[bool] = (_coconut_op_U2b_U2b)([False,], (lambda: on))  #53 (line in Coconut source)
    on: Stream[bool] = mux(cold, True, mux(hot, False, wasOn))  #54 (line in Coconut source)

    # How often in a row the sensor has said the same, up to PATIENCE:
    last: Stream[Word8] = (_coconut_op_U2b_U2b)([Word8(0),], sensor)  #57 (line in Coconut source)
    same: Stream[Word8] = (_coconut_op_U2b_U2b)([Word8(0),], (lambda: repeated))  #58 (line in Coconut source)
    repeated: Stream[Word8] = mux(  #59 (line in Coconut source)
        sensor == last, mux(same < PATIENCE, same + 1, same), 0)  #60 (line in Coconut source)
    turnOn, turnOff = (_coconut_op_U26_U26)(on, not_(wasOn)), (_coconut_op_U26_U26)(not_(on), wasOn)  #62 (line in Coconut source)

    @do  #64 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Spec": lambda: not TYPE_CHECKING and Spec})  #65 (line in Coconut source)
    async def spec() -> Spec:  #65 (line in Coconut source)
        await trigger("turn_on", turnOn, [arg(celsius),])  #66 (line in Coconut source)
        await trigger("turn_off", turnOff, [arg(celsius),])  #67 (line in Coconut source)
        await trigger("broken", repeated == PATIENCE, [arg(sensor),])  #68 (line in Coconut source)
        await prop("never turned on and off at once", forAll(not_((_coconut_op_U26_U26)(turnOn, turnOff))))  #69 (line in Coconut source)
        await prop("off when it's hot", forAll((_coconut_op_U3d_U3d_U3e)(hot, not_(on))))  #70 (line in Coconut source)
        await prop("never more patient than that", forAll(repeated <= PATIENCE))  #71 (line in Coconut source)
        await prop("only turned on when it's cold", forAll((_coconut_op_U3d_U3d_U3e)(turnOn, cold)))  #72 (line in Coconut source)
        await prop("always off", forAll(not_(on)))  #73 (line in Coconut source)
        return pure(())  #74 (line in Coconut source)


    return _coconut_tail_call_of(spec)()  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monitor)  #46 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def run(samples: _coconut.typing.Sequence[int]) -> IO[T.Any]:  #79 (line in Coconut source)
    """What the monitor does for some samples."""  #80 (line in Coconut source)
    return _coconut_tail_call_of((bind))(reify(monitor(samples)),  #81 (line in Coconut source)
        (lambda spec: putStr(interpret(Table(), len(samples), spec))))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def prove() -> IO[T.Any]:  #86 (line in Coconut source)
    """Whether it does what it should. One of the properties isn't true, to show what that's like."""  #87 (line in Coconut source)
    if TYPE_CHECKING:  #88 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(putStrLn(f"{name}: {explained(result)}")) for [name, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #91 (line in Coconut source)
    else:  #88 (line in Coconut source)
        @_coconut_tco  #88 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #88 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #88 (line in Coconut source)
                _coconut_match_set_name_result = _coconut.unmatched  #88 (line in Coconut source)
                name = _coconut.unmatched  #91 (line in Coconut source)
                result = _coconut.unmatched  #91 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, result))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #88 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, result))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_0[0]  #88 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_0[1]  #88 (line in Coconut source)
            if _coconut_match_kwargs:  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, result))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
            name = _coconut_match_set_name_name  #88 (line in Coconut source)
            result = _coconut_match_set_name_result  #88 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #88 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)(f"{name}: {explained(result)}")  #91 (line in Coconut source)

    return _coconut_tail_call_of((bind))(  #91 (line in Coconut source)
        (bind)(  #90 (line in Coconut source)
        reify(monitor()),  #89 (line in Coconut source)
        _coconut_partial(proveWithCounterExample, cdcl)),  #90 (line in Coconut source)
        _coconut_lambda_partial(mapM_, ((lambda _coconut_lambda_arg_0: ([(putStrLn(f"{name}: {explained(result)}")) for [name, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prove)  #86 (line in Coconut source)


if TYPE_CHECKING:  #95 (line in Coconut source)
    def explained(result: SatResultCex) -> str:  #95 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #95 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(ValidCex, 0)[0] or ValidCex) or _coconut.isinstance(result, _coconut.unhandled_data_type(UnknownCex, 0)[0] or UnknownCex) or _coconut.isinstance(result, _coconut.unhandled_data_type(InvalidCex, 1)[0] or InvalidCex):  #95 (line in Coconut source)
                pass  #95 (line in Coconut source)
            else:  #95 (line in Coconut source)
                _coconut.match_must_be_total(result)  #95 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ValidCex, 'ValidCex', 0)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, UnknownCex, 'UnknownCex', 0)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, InvalidCex, 'InvalidCex', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ValidCex, _coconut.typing.cast(ValidCex, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #97 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_0):  #97 (line in Coconut source)
            return "always"  #97 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(UnknownCex, _coconut.typing.cast(UnknownCex, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #98 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_1):  #98 (line in Coconut source)
            return "unknown"  #98 (line in Coconut source)
        if _coconut.isinstance(result, InvalidCex):  #99 (line in Coconut source)
            found = _coconut.data_fields_tuple(_coconut.fields_of(InvalidCex)(result))[0]  #99 (line in Coconut source)
            return (f"not in step {found.failingStep} if " + ", ".join(  #100 (line in Coconut source)
                    [f"{name} is {' '.join(_coconut.map(str, values))}"  #101 (line in Coconut source)
                    for name, values in found.concreteExternValues.items()]))  #102 (line in Coconut source)


        raise _coconut.NotImplementedError  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'SatResultCex', "return": 'str'})  #95 (line in Coconut source)
    def explained(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        if not _coconut_match_check_0:  #97 (line in Coconut source)
            if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, ValidCex if TYPE_CHECKING or _coconut_type(ValidCex) is _coconut_type else _coconut_checkable(ValidCex)):  #97 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, ValidCex, 'ValidCex', 0)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #97 (line in Coconut source)
                        _coconut_match_check_0 = None  #97 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, ValidCex, 'ValidCex', 0, ())  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)

                return "always"  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, UnknownCex if TYPE_CHECKING or _coconut_type(UnknownCex) is _coconut_type else _coconut_checkable(UnknownCex)):  #98 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, UnknownCex, 'UnknownCex', 0)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_0 = True  #98 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #98 (line in Coconut source)
                        _coconut_match_check_0 = None  #98 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, UnknownCex, 'UnknownCex', 0, ())  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)

                return "unknown"  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, InvalidCex if TYPE_CHECKING or _coconut_type(InvalidCex) is _coconut_type else _coconut_checkable(InvalidCex)):  #99 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, InvalidCex, 'InvalidCex', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_6[0]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #99 (line in Coconut source)
                        _coconut_match_check_0 = None  #99 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, InvalidCex, 'InvalidCex', 1, ())  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                found = _coconut_match_set_name_found  #99 (line in Coconut source)

                return (f"not in step {found.failingStep} if " + ", ".join(  #100 (line in Coconut source)
                        [f"{name} is {' '.join(_coconut.map(str, values))}"  #101 (line in Coconut source)
                        for name, values in found.concreteExternValues.items()]))  #102 (line in Coconut source)



        if not _coconut_match_check_0:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def explained', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #95 (line in Coconut source)




@_coconut_tco  #107 (line in Coconut source)
def compile(directory: str) -> IO[T.Any]:  #107 (line in Coconut source)
    """Writes the C."""  #108 (line in Coconut source)
    return _coconut_tail_call_of((bind))(reify(monitor()), _coconut_partial(compileWith,  #109 (line in Coconut source)
        CSettings(cSettingsOutputDirectory=directory), "heater"))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compile)  #107 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def main(args: _coconut.typing.Sequence[str]) -> IO[T.Any]:  #114 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #116 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) >= 1 and _coconut.bool():  #116 (line in Coconut source)
            _coconut_case_item_0 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            assert _coconut_case_item_0 == "run"  #116 (line in Coconut source)
            samples = _coconut.list(args)[1:]  #116 (line in Coconut source)
            return run([int(x) for x in samples])  #116 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #117 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1 and _coconut.bool():  #117 (line in Coconut source)
            _coconut_case_item_1 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #117 (line in Coconut source)
            assert _coconut_case_item_1 == "prove"  #117 (line in Coconut source)
            return prove()  #117 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #118 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 2 and _coconut.bool():  #118 (line in Coconut source)
            _coconut_case_item_2 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)
            assert _coconut_case_item_2 == "compile"  #118 (line in Coconut source)
            directory = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)
            return compile(directory)  #118 (line in Coconut source)
        return putStrLn((("" if __doc__ is None else __doc__)).strip())  #119 (line in Coconut source)


else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": '_coconut.typing.Sequence[str]', "return": 'IO[T.Any]'})  #114 (line in Coconut source)
    def main(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        if not _coconut_match_check_1:  #116 (line in Coconut source)
            if not TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #116 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #116 (line in Coconut source)
                if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #116 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) >= 1) and (_coconut_match_temp_7[0] == "run"):  #116 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.list(_coconut_match_temp_7)[1:]  #116 (line in Coconut source)
                        _coconut_match_set_name_samples = _coconut_match_temp_8  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_1 = True  #116 (line in Coconut source)
                if _coconut_match_check_1:  #116 (line in Coconut source)
                    samples = _coconut_match_set_name_samples  #116 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #116 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(["run"] + samples)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)

                    return _coconut_tail_call_of(run)([int(x) for x in samples])  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #117 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #117 (line in Coconut source)
                if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #117 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 1) and (_coconut_match_temp_9[0] == "prove"):  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_1 = True  #117 (line in Coconut source)
                if _coconut_match_check_1:  #117 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #117 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(["prove"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)

                    return _coconut_tail_call_of(prove)()  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #118 (line in Coconut source)
                if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #118 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2) and (_coconut_match_temp_10[0] == "compile"):  #118 (line in Coconut source)
                        _coconut_match_set_name_directory = _coconut_match_temp_10[1]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_1 = True  #118 (line in Coconut source)
                if _coconut_match_check_1:  #118 (line in Coconut source)
                    directory = _coconut_match_set_name_directory  #118 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #118 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(["compile", directory])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)

                    return _coconut_tail_call_of(compile)(directory)  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)

                return _coconut_tail_call_of(putStrLn)((("" if __doc__ is None else __doc__)).strip())  #119 (line in Coconut source)



        if _coconut_match_check_1 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def main', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




if __name__ == "__main__":  #122 (line in Coconut source)
    unIO(main(sys.argv[1:]))  #123 (line in Coconut source)
