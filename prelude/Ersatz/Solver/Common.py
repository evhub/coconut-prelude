#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5b41865b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Ersatz/Solver/Common.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Solver.Common: what the solvers that are other programs share.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Control.Exception import throwIO  #11 (line in Coconut source)
from prelude.Data.List import lines  #12 (line in Coconut source)
from prelude.Data.List import words  #12 (line in Coconut source)
from prelude.Ersatz.Problem import dimacs  #13 (line in Coconut source)
from prelude.Ersatz.Problem import SAT  #13 (line in Coconut source)
from prelude.Ersatz.Solution import Result  #14 (line in Coconut source)
from prelude.Ersatz.Solution import Satisfied  #14 (line in Coconut source)
from prelude.Ersatz.Solution import Solver  #14 (line in Coconut source)
from prelude.Ersatz.Solution import Unsatisfied  #14 (line in Coconut source)
from prelude.Ersatz.Solution import Unsolved  #14 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #15 (line in Coconut source)
from prelude.System.Exit import ExitCode  #16 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #16 (line in Coconut source)
from prelude.System.IO.Error import tryIOError  #17 (line in Coconut source)
from prelude.System.IO.Temp import withSystemTempDirectory  #18 (line in Coconut source)
from prelude.System.Process import readProcessWithExitCode  #19 (line in Coconut source)


if TYPE_CHECKING:  #22 (line in Coconut source)
    Solved = _coconut.TypeAliasType("Solved", '(_coconut.typing.Tuple[Result, T.Mapping[int, bool]])')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Solved = _coconut_type_alias('Solved', '(_coconut.typing.Tuple[Result, T.Mapping[int, bool]])', _coconut.globals())  #22 (line in Coconut source)



@_coconut_tco  #25 (line in Coconut source)
def withTempFiles(  #25 (line in Coconut source)
    problemExt: str,  #26 (line in Coconut source)
    solutionExt: str,  #27 (line in Coconut source)
    func: _coconut.typing.Callable[[str, str], T.Any]  #28 (line in Coconut source)
    ) -> T.Any:  #29 (line in Coconut source)
    """
    withTempFiles :: MonadIO m => FilePath -> FilePath -> (FilePath -> FilePath -> IO a) -> m a
    -- with names for a problem's file and a solution's, whose extensions are given
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(withSystemTempDirectory)(  #34 (line in Coconut source)
        "ersatz",  #35 (line in Coconut source)
        (lambda directory: func(  #36 (line in Coconut source)
            f"{directory}/problem{problemExt}", f"{directory}/solution{solutionExt}")))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempFiles)  #25 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def resultOf(code: ExitCode) -> Result:  #42 (line in Coconut source)
        """
    resultOf :: ExitCode -> Result
    """  #42 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ExitFailure, 'ExitFailure', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ExitFailure, 'ExitFailure', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        if _coconut.isinstance(code, ExitFailure) and _coconut.bool():  #47 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(ExitFailure)(code))[0]  #47 (line in Coconut source)
            assert _coconut_case_item_0 == 10  #47 (line in Coconut source)
            return Satisfied()  #47 (line in Coconut source)
        if _coconut.isinstance(code, ExitFailure) and _coconut.bool():  #48 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(ExitFailure)(code))[0]  #48 (line in Coconut source)
            assert _coconut_case_item_1 == 20  #48 (line in Coconut source)
            return Unsatisfied()  #48 (line in Coconut source)
        return Unsolved()  #49 (line in Coconut source)


else:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    @_coconut_match_params('1 code', {"code": 'ExitCode', "return": 'Result'})  #42 (line in Coconut source)
    def resultOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)
        """
    resultOf :: ExitCode -> Result
    """  #42 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        if not TYPE_CHECKING:  #42 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #42 (line in Coconut source)
        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if not TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], ExitFailure if TYPE_CHECKING or _coconut_type(ExitFailure) is _coconut_type else _coconut_checkable(ExitFailure))) if _coconut_match_args_len == 1 else False  #47 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #47 (line in Coconut source)
                if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #47 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, ExitFailure if TYPE_CHECKING or _coconut_type(ExitFailure) is _coconut_type else _coconut_checkable(ExitFailure))):  #47 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, ExitFailure, 'ExitFailure', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[0] == 10):  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_0 = True  #47 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #47 (line in Coconut source)
                            _coconut_match_check_0 = None  #47 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, ExitFailure, 'ExitFailure', 1, ())  #47 (line in Coconut source)
                if _coconut_match_check_0:  #47 (line in Coconut source)

                    return _coconut_tail_call_of(Satisfied)()  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #48 (line in Coconut source)
                if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #48 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, ExitFailure if TYPE_CHECKING or _coconut_type(ExitFailure) is _coconut_type else _coconut_checkable(ExitFailure))):  #48 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ExitFailure, 'ExitFailure', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_2 else _coconut_match_temp_2  # type: _coconut_matched_fields  #48 (line in Coconut source)
                        if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == 20):  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_0 = True  #48 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #48 (line in Coconut source)
                            _coconut_match_check_0 = None  #48 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, ExitFailure, 'ExitFailure', 1, ())  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)

                    return _coconut_tail_call_of(Unsatisfied)()  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)

                return _coconut_tail_call_of(Unsolved)()  #49 (line in Coconut source)



        if not _coconut_match_check_0:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def resultOf', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #42 (line in Coconut source)




class NoSolvers(Exception):  #52 (line in Coconut source)
    """
    newtype NoSolvers = NoSolvers [IOError]
    -- that none of the solvers could be run, with what went wrong with each
    """  #56 (line in Coconut source)

    def __init__(self, errors: _coconut.typing.Sequence[Exception]) -> None:  #58 (line in Coconut source)
        super().__init__(errors)  #59 (line in Coconut source)
        self.errors = errors  # NOQA (initialization)  #60 (line in Coconut source)


    def __str__(self) -> str:  #62 (line in Coconut source)
        return "no ersatz solvers were found"  #62 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #62 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #62 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def trySolvers(solvers: _coconut.typing.Sequence[Solver]) -> Solver:  #65 (line in Coconut source)
    """
    trySolvers :: [Solver s IO] -> Solver s IO
    -- the first of some solvers that's installed
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(Solver)(solvers[0].start, lambda problem: _try_each(solvers, problem, ()))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trySolvers)  #65 (line in Coconut source)


@do  #73 (line in Coconut source)
@_coconut_lazy_annotated  #74 (line in Coconut source)
async def _try_each(  #74 (line in Coconut source)
    solvers: _coconut.typing.Sequence[Solver],  #75 (line in Coconut source)
    problem: T.Any,  #76 (line in Coconut source)
    errors: T.Tuple[Exception, ...]  #77 (line in Coconut source)
    ) -> IO[Solved]:  #78 (line in Coconut source)
    if not solvers:  #79 (line in Coconut source)
        return throwIO(NoSolvers(errors))  #80 (line in Coconut source)
    _coconut_case_match_to_0 = await tryIOError(solvers[0](problem))  #81 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #82 (line in Coconut source)
        _coconut_match_set_name_exc = _coconut.unmatched  #82 (line in Coconut source)
        exc = _coconut.unmatched  #82 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #82 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #82 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_match_temp_4[0]  #82 (line in Coconut source)
            _coconut_case_match_check_0 = True  #82 (line in Coconut source)
    if _coconut_case_match_check_0:  #82 (line in Coconut source)
        exc = _coconut_match_set_name_exc  #82 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
        return _try_each(solvers[1:], problem, (*errors, exc))  #83 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #84 (line in Coconut source)
            _coconut_match_set_name_solved = _coconut.unmatched  #84 (line in Coconut source)
            solved = _coconut.unmatched  #84 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #84 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #84 (line in Coconut source)
                _coconut_match_set_name_solved = _coconut_match_temp_5[0]  #84 (line in Coconut source)
                _coconut_case_match_check_0 = True  #84 (line in Coconut source)
        if _coconut_case_match_check_0:  #84 (line in Coconut source)
            solved = _coconut_match_set_name_solved  #84 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
            return pure(solved)  #85 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #81 (line in Coconut source)
                _coconut.match_already_handled()  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #81 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #81 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def parseSolution5(text: str) -> T.Dict[int, bool]:  #88 (line in Coconut source)
    """
    parseSolution5 :: String -> IntMap Bool
    -- from the lines that start with a v, in the output of most solvers
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(literals)(  #93 (line in Coconut source)
        (word for line in lines(text) if line.startswith("v") for word in words(line[1:])))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSolution5)  #88 (line in Coconut source)


def literals(found: _coconut.typing.Iterable[str]) -> T.Dict[int, bool]:  #98 (line in Coconut source)
    """The values of variables, from literals that are true."""  #99 (line in Coconut source)
    return {abs(n): n > 0 for n in map(int, found) if n != 0}  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(literals)  #98 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def satSolver(run: _coconut.typing.Callable[[str], IO[Solved]]) -> Solver:  #103 (line in Coconut source)
    """A solver that's a program, given how to run it on a file."""  #104 (line in Coconut source)
    return _coconut_tail_call_of(Solver)(  #105 (line in Coconut source)
        SAT(),  #106 (line in Coconut source)
        (lambda problem: withTempFiles(".cnf", "", lambda path, _: (  #107 (line in Coconut source)
            writeFile(path, dimacs(problem)).__bind__(lambda _: run(path))))))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satSolver)  #103 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def printingSolver(program: str) -> Solver:  #113 (line in Coconut source)
    """A solver that takes a file, and prints its solution."""  #114 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            path = _coconut.typing.cast(_coconut.typing.Any, None)  #115 (line in Coconut source)
        else:  #115 (line in Coconut source)
            try: path = _coconut_lambda_locals_0['path'] if 'path' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #115 (line in Coconut source)
            except _coconut.NameError: pass  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((resultOf(code), parseSolution5(out))) for [code, out, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #116 (line in Coconut source)
        else:  #115 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #115 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_set_name_code = _coconut.unmatched  #115 (line in Coconut source)
                    _coconut_match_set_name_out = _coconut.unmatched  #115 (line in Coconut source)
                    code = _coconut.unmatched  #116 (line in Coconut source)
                    out = _coconut.unmatched  #116 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #115 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((code, out, _))', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #115 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 3)):  #115 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((code, out, _))', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_6[0]  #115 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_match_temp_6[1]  #115 (line in Coconut source)
                if _coconut_match_kwargs:  #115 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((code, out, _))', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)
                code = _coconut_match_set_name_code  #115 (line in Coconut source)
                out = _coconut_match_set_name_out  #115 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #115 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((code, out, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)
                return (resultOf(code), parseSolution5(out))  #116 (line in Coconut source)

        return _coconut_lambda_0  #115 (line in Coconut source)
    return _coconut_tail_call_of(satSolver)(lambda path: readProcessWithExitCode(program, [path,], "").__fmap__(  #115 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((resultOf(code), parseSolution5(out))) for [code, out, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #116 (line in Coconut source)
        (lambda: (lambda: path, )))))))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printingSolver)  #113 (line in Coconut source)


__all__ = [  #120 (line in Coconut source)
    "Solved",  #121 (line in Coconut source)
    "withTempFiles",  #122 (line in Coconut source)
    "resultOf",  #123 (line in Coconut source)
    "NoSolvers",  #124 (line in Coconut source)
    "trySolvers",  #125 (line in Coconut source)
    "parseSolution5",  #126 (line in Coconut source)
    "literals",  #127 (line in Coconut source)
    "satSolver",  #128 (line in Coconut source)
    "printingSolver"]  #129 (line in Coconut source)
