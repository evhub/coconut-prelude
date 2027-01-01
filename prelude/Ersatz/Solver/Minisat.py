#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2eda9b34

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Ersatz/Solver/Minisat.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Solver.Minisat: MiniSat, and CryptoMiniSat.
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
from prelude.base.io import readFile  #9 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #11 (line in Coconut source)
from prelude.Data.List import words  #12 (line in Coconut source)
from prelude.Ersatz.Problem import dimacs  #13 (line in Coconut source)
from prelude.Ersatz.Problem import SAT  #13 (line in Coconut source)
from prelude.Ersatz.Solution import Solver  #14 (line in Coconut source)
from prelude.Ersatz.Solver.Common import literals  #15 (line in Coconut source)
from prelude.Ersatz.Solver.Common import printingSolver  #15 (line in Coconut source)
from prelude.Ersatz.Solver.Common import resultOf  #15 (line in Coconut source)
from prelude.Ersatz.Solver.Common import Solved  #15 (line in Coconut source)
from prelude.Ersatz.Solver.Common import trySolvers  #15 (line in Coconut source)
from prelude.Ersatz.Solver.Common import withTempFiles  #15 (line in Coconut source)
from prelude.System.IO.Error import tryIOError  #18 (line in Coconut source)
from prelude.System.Process import readProcessWithExitCode  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def minisatPath(path: str) -> Solver:  #22 (line in Coconut source)
    """
    minisatPath :: MonadIO m => FilePath -> Solver SAT m
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(Solver)(SAT(), lambda problem: withTempFiles(".cnf", "", _coconut_partial(_run, path, problem)))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minisatPath)  #22 (line in Coconut source)


@do  #29 (line in Coconut source)
@_coconut_lazy_annotated  #30 (line in Coconut source)
async def _run(  #30 (line in Coconut source)
    program: str,  #31 (line in Coconut source)
    problem: T.Any,  #32 (line in Coconut source)
    problemPath: str,  #33 (line in Coconut source)
    solutionPath: str  #34 (line in Coconut source)
    ) -> IO[Solved]:  #35 (line in Coconut source)
    await writeFile(problemPath, dimacs(problem))  #36 (line in Coconut source)
    code, _, _ = await readProcessWithExitCode(program, [problemPath, solutionPath], "")  #37 (line in Coconut source)
    _coconut_case_match_to_0 = await tryIOError(readFile(solutionPath))  #38 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #39 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #39 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #39 (line in Coconut source)
            _coconut_case_match_check_0 = True  #39 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #39 (line in Coconut source)
        return pure((resultOf(code), {}))  #40 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #41 (line in Coconut source)
        if TYPE_CHECKING:  #41 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #41 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #41 (line in Coconut source)
            text = _coconut.unmatched  #41 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #41 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #41 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_1[0]  #41 (line in Coconut source)
                _coconut_case_match_check_0 = True  #41 (line in Coconut source)
        if _coconut_case_match_check_0:  #41 (line in Coconut source)
            text = _coconut_match_set_name_text  #41 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #41 (line in Coconut source)
            return pure((resultOf(code), _solution(words(text))))  #42 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #38 (line in Coconut source)
        if TYPE_CHECKING:  #38 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #38 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #38 (line in Coconut source)
                _coconut.match_already_handled()  #38 (line in Coconut source)
            else:  #38 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #38 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #38 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def _solution(printed: _coconut.typing.Sequence[str]) -> T.Dict[int, bool]:  #45 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((printed,)))  #47 (line in Coconut source)
        if _coconut.isinstance(printed, _coconut.abc.Sequence) and not _coconut.isinstance(printed, (_coconut.str, _coconut.bytes)) and _coconut.len(printed) >= 1 and _coconut.bool():  #47 (line in Coconut source)
            _coconut_case_item_0 = printed[0]  # pyright: ignore[reportGeneralTypeIssues]  #47 (line in Coconut source)
            assert _coconut_case_item_0 == "SAT"  #47 (line in Coconut source)
            found = _coconut.list(printed)[1:]  #47 (line in Coconut source)
            return literals(found)  #47 (line in Coconut source)
        return {}  #48 (line in Coconut source)


else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('1 printed', {"printed": '_coconut.typing.Sequence[str]', "return": 'T.Dict[int, bool]'})  #45 (line in Coconut source)
    def _solution(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #47 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) >= 1) and (_coconut_match_temp_2[0] == "SAT"):  #47 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut.list(_coconut_match_temp_2)[1:]  #47 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_3  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                found = _coconut_match_set_name_found  #47 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #47 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(["SAT"] + found)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #47 (line in Coconut source)

                return _coconut_tail_call_of(literals)(found)  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)

                return {}  #48 (line in Coconut source)



        if _coconut_match_check_0 is False:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _solution', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




@_coconut_tco  #51 (line in Coconut source)
def cryptominisat5Path(path: str) -> Solver:  #51 (line in Coconut source)
    """
    cryptominisat5Path :: MonadIO m => FilePath -> Solver SAT m
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(printingSolver)(path)  #55 (line in Coconut source)


# minisat, cryptominisat, cryptominisat5, anyminisat :: MonadIO m => Solver SAT m
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cryptominisat5Path)  #51 (line in Coconut source)


minisat: Solver = minisatPath("minisat")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
cryptominisat: Solver = minisatPath("cryptominisat")  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
cryptominisat5: Solver = cryptominisat5Path("cryptominisat5")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
#: whichever of those is installed
anyminisat: Solver = trySolvers([cryptominisat5, cryptominisat, minisat])  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)


__all__ = [  #66 (line in Coconut source)
    "minisat",  #67 (line in Coconut source)
    "cryptominisat",  #68 (line in Coconut source)
    "minisatPath",  #69 (line in Coconut source)
    "cryptominisat5",  #70 (line in Coconut source)
    "cryptominisat5Path",  #71 (line in Coconut source)
    "anyminisat"]  #72 (line in Coconut source)
