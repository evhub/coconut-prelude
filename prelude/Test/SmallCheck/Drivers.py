#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x855a8122

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../prelude-source/Test/SmallCheck/Drivers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.SmallCheck.Drivers: ways to check a property.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import putStrLn  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #10 (line in Coconut source)
from prelude.Data.IORef import newIORef  #10 (line in Coconut source)
from prelude.Data.IORef import readIORef  #10 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import Argument  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import AtLeastTwo  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import BadTest  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import CounterExample  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import Exist  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import ExistUnique  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import GoodTest  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import NotExist  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import PropertyFailure  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import PropertyFalse  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import PropertySuccess  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import PropertyTrue  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import Reason  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import TestQuality  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import Vacuously  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import assertProperty  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import ppFailure  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import runProperty  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import test  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Depth  #16 (line in Coconut source)


@do  #19 (line in Coconut source)
async def smallCheck(depth: Depth, prop: T.Any) -> IO[Unit]:  #20 (line in Coconut source)
    """
    smallCheck :: Testable IO a => Depth -> a -> IO ()
    -- check a property up to a depth, and print what was found:
    --  smallCheck(3, def (n: int) => n < 3) prints
    --     Failed test no. 6.
    --     there exists 3 such that
    --       condition is false
    """  #28 (line in Coconut source)
    counts = await newIORef((0, 0))  #29 (line in Coconut source)
    failure = await smallCheckWithHook(  #30 (line in Coconut source)
        depth, lambda quality: modifyIORef(counts, _coconut_partial(_count, quality)), prop)  #31 (line in Coconut source)
    good, bad = await readIORef(counts)  #33 (line in Coconut source)
    return putStrLn(_report(good + bad, bad, failure))  #34 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(smallCheck)  #19 (line in Coconut source)


def _count(quality: TestQuality, counts: (_coconut.typing.Tuple[int, int])) -> (_coconut.typing.Tuple[int, int]):  #37 (line in Coconut source)
    return ((counts[0] + 1, counts[1])  #38 (line in Coconut source)
        if (isinstance)(quality, GoodTest)  #39 (line in Coconut source)
        else (counts[0], counts[1] + 1))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #37 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    def _report(tests: int, bad: int, failure: Maybe[PropertyFailure]) -> str:  #44 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #44 (line in Coconut source)
            if _coconut.isinstance(failure, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(failure, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #44 (line in Coconut source)
                pass  #44 (line in Coconut source)
            else:  #44 (line in Coconut source)
                _coconut.match_must_be_total(failure)  #44 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #47 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        if _coconut.isinstance(failure, Just):  #46 (line in Coconut source)
            _coconut_case_failure_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(failure))[0]  #46 (line in Coconut source)
            return f"Failed test no. {tests}.\n{ppFailure(_coconut_case_failure_0)}"  #46 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #47 (line in Coconut source)
        if bad == 0 and _coconut.is_instance(failure, _coconut_case_instance_0):  #47 (line in Coconut source)
            return f"Completed {tests} tests without failure."  #47 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #48 (line in Coconut source)
        if _coconut.is_instance(failure, _coconut_case_instance_1):  #48 (line in Coconut source)
            return f"Completed {tests} tests without failure.\nBut {bad} did not meet ==> condition."  #49 (line in Coconut source)


        raise _coconut.NotImplementedError  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    @_coconut_match_params('3 tests, bad, failure', {"tests": 'int', "bad": 'int', "failure": 'Maybe[PropertyFailure]', "return": 'str'})  #44 (line in Coconut source)
    def _report(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        if not _coconut_match_check_0:  #46 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tests" not in _coconut_match_kwargs):  #46 (line in Coconut source)
                _coconut_match_set_name_tests = _coconut_match_args[0]  #46 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #46 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just):  #46 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #46 (line in Coconut source)
                        _coconut_match_set_name_failure = _coconut_match_temp_1[0]  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #46 (line in Coconut source)
                        _coconut_match_check_0 = None  #46 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #46 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #46 (line in Coconut source)

                return f"Failed test no. {tests}.\n{ppFailure(failure)}"  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tests" not in _coconut_match_kwargs):  #47 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #47 (line in Coconut source)
                    _coconut_match_set_name_tests = _coconut_match_args[0]  #47 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #47 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Nothing):  #47 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_0 = True  #47 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #47 (line in Coconut source)
                            _coconut_match_check_0 = None  #47 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #47 (line in Coconut source)

                return f"Completed {tests} tests without failure."  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tests" not in _coconut_match_kwargs) and ("bad" not in _coconut_match_kwargs):  #48 (line in Coconut source)
                _coconut_match_set_name_tests = _coconut_match_args[0]  #48 (line in Coconut source)
                _coconut_match_set_name_bad = _coconut_match_args[1]  #48 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing):  #48 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #48 (line in Coconut source)
                        _coconut_match_check_0 = None  #48 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #48 (line in Coconut source)
                bad = _coconut_match_set_name_bad  #48 (line in Coconut source)

                return f"Completed {tests} tests without failure.\nBut {bad} did not meet ==> condition."  #49 (line in Coconut source)



        if not _coconut_match_check_0:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _report', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #44 (line in Coconut source)




@_coconut_tco  #52 (line in Coconut source)
def smallCheckM(depth: Depth, prop: T.Any) -> T.Any:  #52 (line in Coconut source)
    """
    smallCheckM :: Testable m a => Depth -> a -> m (Maybe PropertyFailure)
    -- the first counterexample
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(runProperty)(depth, None, test(prop))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smallCheckM)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def smallCheckWithHook(depth: Depth, hook: _coconut.typing.Callable[[TestQuality], T.Any], prop: T.Any) -> T.Any:  #60 (line in Coconut source)
    """
    smallCheckWithHook :: Testable m a => Depth -> (TestQuality -> m ()) -> a -> m (Maybe PropertyFailure)
    -- smallCheckM, which also tells the hook about each test
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(runProperty)(depth, hook, test(prop))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smallCheckWithHook)  #60 (line in Coconut source)


__all__ = [  #68 (line in Coconut source)
    "smallCheck",  #69 (line in Coconut source)
    "smallCheckM",  #70 (line in Coconut source)
    "smallCheckWithHook",  #71 (line in Coconut source)
    "assertProperty",  #72 (line in Coconut source)
    "test",  #73 (line in Coconut source)
    "ppFailure",  #74 (line in Coconut source)
    "PropertyFailure",  #75 (line in Coconut source)
    "NotExist",  #76 (line in Coconut source)
    "AtLeastTwo",  #77 (line in Coconut source)
    "CounterExample",  #78 (line in Coconut source)
    "PropertyFalse",  #79 (line in Coconut source)
    "PropertySuccess",  #80 (line in Coconut source)
    "Exist",  #81 (line in Coconut source)
    "ExistUnique",  #82 (line in Coconut source)
    "PropertyTrue",  #83 (line in Coconut source)
    "Vacuously",  #84 (line in Coconut source)
    "Argument",  #85 (line in Coconut source)
    "Reason",  #86 (line in Coconut source)
    "TestQuality",  #87 (line in Coconut source)
    "GoodTest",  #88 (line in Coconut source)
    "BadTest"]  #89 (line in Coconut source)
