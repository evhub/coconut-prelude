#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x209000e5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Solver/Default.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Solver.Default: the solver that's used if there's no other wish: the prelude's own, and
Z3 for what that one can't decide, if Z3 is installed.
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



import shutil as _shutil  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Data.SBV.Core.Data import SBV  #9 (line in Coconut source)
from prelude.Data.SBV.SMTLib import ProgramSolver  #10 (line in Coconut source)
from prelude.Data.SBV.Solver.Own import Model  #11 (line in Coconut source)
from prelude.Data.SBV.Solver.Own import Optimum  #11 (line in Coconut source)
from prelude.Data.SBV.Solver.Own import OwnSolver  #11 (line in Coconut source)
from prelude.Data.SBV.Solver.Search import Undecided  #12 (line in Coconut source)


class DefaultSolver():  #15 (line in Coconut source)
    """Two solvers that are told the same, of which the second is only asked if it has to be."""  #16 (line in Coconut source)

    def __init__(self, first: OwnSolver, second: _coconut.typing.Optional[ProgramSolver]):  #18 (line in Coconut source)
        self.first = first  # NOQA (initialization)  #19 (line in Coconut source)
        self.second = second  # NOQA (initialization)  #20 (line in Coconut source)
        self.found: _coconut.typing.Optional[Model] = None  # NOQA (initialization)  #21 (line in Coconut source)
        self.blamed: T.List[SBV[bool]] = []  # NOQA (initialization)  #22 (line in Coconut source)
        self.why = ""  # NOQA (initialization)  #23 (line in Coconut source)


    def constrain(self, x: SBV[bool]) -> None:  #25 (line in Coconut source)
        consume((solver.constrain(x) for solver in self.solvers()))  #26 (line in Coconut source)


    def push(self) -> None:  #28 (line in Coconut source)
        consume((solver.push() for solver in self.solvers()))  #29 (line in Coconut source)


    def pop(self) -> None:  #31 (line in Coconut source)
        consume((solver.pop() for solver in self.solvers()))  #32 (line in Coconut source)


    def solvers(self) -> T.List[T.Any]:  #34 (line in Coconut source)
        return [self.first,] if self.second is None else [self.first, self.second]  #35 (line in Coconut source)


    def check(self, assumed: _coconut.typing.Sequence[SBV[bool]]=()) -> str:  #37 (line in Coconut source)
        """Whether there's a solution: "sat", "unsat", or "unknown"."""  #38 (line in Coconut source)
        for_certain = self.first.check(assumed)  #39 (line in Coconut source)
        asked = for_certain == "unknown" and self.second is not None  #40 (line in Coconut source)
        solver: T.Any = self.second if asked else self.first  #41 (line in Coconut source)
        answer = solver.check(assumed) if asked else for_certain  #42 (line in Coconut source)
        self.found, self.blamed = solver.found, solver.blamed  # NOQA (a solver's state)  #43 (line in Coconut source)
        self.why = ("" if answer != "unknown" else solver.reasonUnknown() if asked else f"{solver.reasonUnknown()} (Z3 isn't installed, which may know more)")  # NOQA (a solver's state)  #44 (line in Coconut source)
        return answer  #49 (line in Coconut source)


    def reasonUnknown(self) -> str:  #51 (line in Coconut source)
        return self.why  #51 (line in Coconut source)


    def maximize(self, x: SBV[T.Any]) -> _coconut.typing.Optional[Optimum]:  #53 (line in Coconut source)
        """The most that something can be while all constraints hold, or None if they can't."""  #54 (line in Coconut source)
        try:  #55 (line in Coconut source)
            best = self.first.maximize(x)  #56 (line in Coconut source)
            self.found = self.first.found  # NOQA (a solver's state)  #57 (line in Coconut source)
            return best  #58 (line in Coconut source)
        except Undecided:  #59 (line in Coconut source)
            if self.second is None:  #60 (line in Coconut source)
                raise  #61 (line in Coconut source)
            other = self.second.maximize(x)  #62 (line in Coconut source)
            self.found = self.second.found  # NOQA (a solver's state)  #63 (line in Coconut source)
            return other  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #64 (line in Coconut source)

def defaultSolver(command: _coconut.typing.Optional[str]) -> DefaultSolver:  #67 (line in Coconut source)
    """The prelude's own solver, and Z3 if there's a command that runs it."""  #68 (line in Coconut source)
    return DefaultSolver(  #69 (line in Coconut source)
        OwnSolver(),  #70 (line in Coconut source)
        None if command is None else ProgramSolver(command, ["-in", "-smt2"]))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultSolver)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def findZ3(command: str) -> _coconut.typing.Optional[str]:  #75 (line in Coconut source)
    """Where Z3 is, if it's installed."""  #76 (line in Coconut source)
    return _coconut_tail_call_of(_shutil.which)(command)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findZ3)  #75 (line in Coconut source)


__all__ = ["DefaultSolver", "defaultSolver", "findZ3"]  #80 (line in Coconut source)
