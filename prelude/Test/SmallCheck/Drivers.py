#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x750b313a

# Compiled with Coconut version 3.4.0-post_dev144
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
from prelude.Test.SmallCheck.Internal import Argument  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import AtLeastTwo  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import BadTest  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import CounterExample  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import Exist  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import ExistUnique  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import GoodTest  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import NotExist  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import PropertyFailure  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import PropertyFalse  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import PropertySuccess  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import PropertyTrue  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import Reason  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import TestQuality  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import Vacuously  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import assertProperty  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import ppFailure  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import runProperty  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Internal import test  #11 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Depth  #32 (line in Coconut source)


@do  #35 (line in Coconut source)
@_coconut_lazy_annotated  #36 (line in Coconut source)
async def smallCheck(depth: Depth, prop: T.Any) -> IO[Unit]:  #36 (line in Coconut source)
    """
    smallCheck :: Testable IO a => Depth -> a -> IO ()
    -- check a property up to a depth, and print what was found:
    --  smallCheck(3, def (n: int) => n < 3) prints
    --     Failed test no. 6.
    --     there exists 3 such that
    --       condition is false
    """  #44 (line in Coconut source)
    counts = await newIORef((0, 0))  #45 (line in Coconut source)
    failure = await smallCheckWithHook(  #46 (line in Coconut source)
        depth, lambda quality: modifyIORef(counts, _coconut_partial(_count, quality)), prop)  #47 (line in Coconut source)
    good, bad = await readIORef(counts)  #49 (line in Coconut source)
    return putStrLn(_report(good + bad, bad, failure))  #50 (line in Coconut source)



def _count(quality: TestQuality, counts: (_coconut.typing.Tuple[int, int])) -> (_coconut.typing.Tuple[int, int]):  #53 (line in Coconut source)
    return ((counts[0] + 1, counts[1])  #54 (line in Coconut source)
        if (isinstance)(quality, GoodTest)  #55 (line in Coconut source)
        else (counts[0], counts[1] + 1))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #53 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    def _report(tests: int, bad: int, failure: Maybe[PropertyFailure]) -> str:  #60 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #60 (line in Coconut source)
            if _coconut.isinstance(failure, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(failure, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #60 (line in Coconut source)
                pass  #60 (line in Coconut source)
            else:  #60 (line in Coconut source)
                _coconut.match_must_be_total(failure)  #60 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        if _coconut.isinstance(failure, Just):  #62 (line in Coconut source)
            _coconut_case_failure_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(failure))[0]  #62 (line in Coconut source)
            return f"Failed test no. {tests}.\n{ppFailure(_coconut_case_failure_0)}"  #62 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #63 (line in Coconut source)
        if bad == 0 and _coconut.is_instance(failure, _coconut_case_instance_0):  #63 (line in Coconut source)
            return f"Completed {tests} tests without failure."  #63 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #64 (line in Coconut source)
        if _coconut.is_instance(failure, _coconut_case_instance_1):  #64 (line in Coconut source)
            return f"Completed {tests} tests without failure.\nBut {bad} did not meet ==> condition."  #65 (line in Coconut source)


        raise _coconut.NotImplementedError  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    @_coconut_match_params('3 tests, bad, failure', {"tests": 'int', "bad": 'int', "failure": 'Maybe[PropertyFailure]', "return": 'str'})  #60 (line in Coconut source)
    def _report(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tests" not in _coconut_match_kwargs):  #62 (line in Coconut source)
                _coconut_match_set_name_tests = _coconut_match_args[0]  #62 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #62 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_failure = _coconut_match_temp_2[0]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #62 (line in Coconut source)
                        _coconut_match_check_0 = None  #62 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Just, 'Just', 1, ())  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #62 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #62 (line in Coconut source)

                return f"Failed test no. {tests}.\n{ppFailure(failure)}"  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tests" not in _coconut_match_kwargs):  #63 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #63 (line in Coconut source)
                    _coconut_match_set_name_tests = _coconut_match_args[0]  #63 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2]  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #63 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_0 = True  #63 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #63 (line in Coconut source)
                            _coconut_match_check_0 = None  #63 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Nothing, 'Nothing', 0, ())  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #63 (line in Coconut source)

                return f"Completed {tests} tests without failure."  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tests" not in _coconut_match_kwargs) and ("bad" not in _coconut_match_kwargs):  #64 (line in Coconut source)
                _coconut_match_set_name_tests = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_set_name_bad = _coconut_match_args[1]  #64 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #64 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_4 or _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #64 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #64 (line in Coconut source)
                        _coconut_match_check_0 = None  #64 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                tests = _coconut_match_set_name_tests  #64 (line in Coconut source)
                bad = _coconut_match_set_name_bad  #64 (line in Coconut source)

                return f"Completed {tests} tests without failure.\nBut {bad} did not meet ==> condition."  #65 (line in Coconut source)



        if not _coconut_match_check_0:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _report', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #60 (line in Coconut source)




@_coconut_tco  #68 (line in Coconut source)
def smallCheckM(depth: Depth, prop: T.Any) -> T.Any:  #68 (line in Coconut source)
    """
    smallCheckM :: Testable m a => Depth -> a -> m (Maybe PropertyFailure)
    -- the first counterexample
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(runProperty)(depth, None, test(prop))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smallCheckM)  #68 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def smallCheckWithHook(depth: Depth, hook: _coconut.typing.Callable[[TestQuality], T.Any], prop: T.Any) -> T.Any:  #76 (line in Coconut source)
    """
    smallCheckWithHook :: Testable m a => Depth -> (TestQuality -> m ()) -> a -> m (Maybe PropertyFailure)
    -- smallCheckM, which also tells the hook about each test
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(runProperty)(depth, hook, test(prop))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smallCheckWithHook)  #76 (line in Coconut source)


__all__ = [  #84 (line in Coconut source)
    "smallCheck",  #85 (line in Coconut source)
    "smallCheckM",  #86 (line in Coconut source)
    "smallCheckWithHook",  #87 (line in Coconut source)
    "assertProperty",  #88 (line in Coconut source)
    "test",  #89 (line in Coconut source)
    "ppFailure",  #90 (line in Coconut source)
    "PropertyFailure",  #91 (line in Coconut source)
    "NotExist",  #92 (line in Coconut source)
    "AtLeastTwo",  #93 (line in Coconut source)
    "CounterExample",  #94 (line in Coconut source)
    "PropertyFalse",  #95 (line in Coconut source)
    "PropertySuccess",  #96 (line in Coconut source)
    "Exist",  #97 (line in Coconut source)
    "ExistUnique",  #98 (line in Coconut source)
    "PropertyTrue",  #99 (line in Coconut source)
    "Vacuously",  #100 (line in Coconut source)
    "Argument",  #101 (line in Coconut source)
    "Reason",  #102 (line in Coconut source)
    "TestQuality",  #103 (line in Coconut source)
    "GoodTest",  #104 (line in Coconut source)
    "BadTest"]  #105 (line in Coconut source)
