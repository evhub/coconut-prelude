#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe2de2448

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Core/Symbolic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Core.Symbolic: descriptions of problems. A Symbolic action makes variables, says what's
true of them, and can ask the solver questions while it goes on.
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



import os as _os  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from inspect import signature as _signature  #8 (line in Coconut source)
from fractions import Fraction  #9 (line in Coconut source)

from prelude.base.classes import liftIO  #11 (line in Coconut source)
from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #14 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #15 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #15 (line in Coconut source)
from prelude.Data.Int import Int8  #16 (line in Coconut source)
from prelude.Data.Int import Int16  #16 (line in Coconut source)
from prelude.Data.Int import Int32  #16 (line in Coconut source)
from prelude.Data.Int import Int64  #16 (line in Coconut source)
from prelude.Data.SBV.Core.Data import choose  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Data import inOrder  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literalOf  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBool  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBV  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBVTypeError  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Data import variable  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import ArrayOf  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Char  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import constructors  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Float  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBounded  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Kind  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import kindOfType  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KReal  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KUnbounded  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Model import Condition  #30 (line in Coconut source)
from prelude.Data.SBV.Core.Model import condition  #30 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sAnd  #30 (line in Coconut source)
from prelude.Data.SBV.Solver.Default import defaultSolver  #31 (line in Coconut source)
from prelude.Data.SBV.Solver.Default import findZ3  #31 (line in Coconut source)
from prelude.Data.SBV.Solver.Own import Model  #32 (line in Coconut source)
from prelude.Data.SBV.Solver.Own import OwnSolver  #32 (line in Coconut source)
from prelude.Data.SBV.SMTLib import ProgramSolver  #33 (line in Coconut source)
from prelude.Data.Word import Word8  #34 (line in Coconut source)
from prelude.Data.Word import Word16  #34 (line in Coconut source)
from prelude.Data.Word import Word32  #34 (line in Coconut source)
from prelude.Data.Word import Word64  #34 (line in Coconut source)
from prelude.typevars import TypeForm  #35 (line in Coconut source)
from prelude.util import type_parts  #36 (line in Coconut source)

# Settings:


class SMTSolver(_coconut.NamedTuple("SMTSolver", [("name", 'str'), ("start", '_coconut.typing.Callable[[SMTConfig], T.Any]')])):  #41 (line in Coconut source)
    """
    data SMTSolver
    -- a solver: its name, and what starts it
    """  #45 (line in Coconut source)

    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('name', 'start')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        name: str  #41 (line in Coconut source)
        start: _coconut.typing.Callable[[SMTConfig], T.Any]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, start,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

    def __repr__(self) -> str:  #47 (line in Coconut source)
        return f"<solver {self.name}>"  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'start'))  #47 (line in Coconut source)

class SMTConfig(_coconut.NamedTuple("SMTConfig", [("solver", 'SMTSolver'), ("isNonModelVar", '_coconut.typing.Callable[[str], bool]'), ("allSatMaxModelCount", '_coconut.typing.Optional[int]'), ("extraArgs", '_coconut.typing.Sequence[str]'), ("solverSetOptions", '_coconut.typing.Sequence[str]'), ("patience", '_coconut.typing.Optional[int]')])):  #50 (line in Coconut source)
    """
    data SMTConfig
    -- which solver to use and how: what variables not to show and not to tell solutions apart by,
    --  how many solutions are enough for allSat, more arguments for solvers that are programs, more
    --  lines at the start of their scripts, and after how many tries the prelude's own gives up
    """  #63 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('solver', 'isNonModelVar', 'allSatMaxModelCount', 'extraArgs', 'solverSetOptions', 'patience')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        solver: SMTSolver  #50 (line in Coconut source)
        isNonModelVar: _coconut.typing.Callable[[str], bool]  #50 (line in Coconut source)
        allSatMaxModelCount: _coconut.typing.Optional[int]  #50 (line in Coconut source)
        extraArgs: _coconut.typing.Sequence[str]  #50 (line in Coconut source)
        solverSetOptions: _coconut.typing.Sequence[str]  #50 (line in Coconut source)
        patience: _coconut.typing.Optional[int]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (solver, isNonModelVar, allSatMaxModelCount, extraArgs, solverSetOptions, patience,) = _coconut.data_field_getters(6)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    def __new__(cls,  #50 (line in Coconut source)
        solver: SMTSolver,  #51 (line in Coconut source)
        isNonModelVar: _coconut.typing.Callable[[str], bool]=const(False),  #52 (line in Coconut source)
        allSatMaxModelCount: _coconut.typing.Optional[int]=None,  #53 (line in Coconut source)
        extraArgs: _coconut.typing.Sequence[str]=(),  #54 (line in Coconut source)
        solverSetOptions: _coconut.typing.Sequence[str]=(),  #55 (line in Coconut source)
        patience: _coconut.typing.Optional[int]=None):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (solver, isNonModelVar, allSatMaxModelCount, extraArgs, solverSetOptions, patience))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #50 (line in Coconut source)
        _field_defaults = {"isNonModelVar": __new__.__defaults__[0], "allSatMaxModelCount": __new__.__defaults__[1], "extraArgs": __new__.__defaults__[2], "solverSetOptions": __new__.__defaults__[3], "patience": __new__.__defaults__[4]}  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('solver', 'isNonModelVar', 'allSatMaxModelCount', 'extraArgs', 'solverSetOptions', 'patience'))  #50 (line in Coconut source)

def _program(name: str, command: str, arguments: _coconut.typing.Sequence[str]) -> SMTConfig:  #66 (line in Coconut source)
    """
    A solver that's a program, whose command and arguments can be given by environment variables,
    such as SBV_Z3 and SBV_Z3_OPTIONS.
    """  #70 (line in Coconut source)
    variable_name = f"SBV_{name.upper()}"  #71 (line in Coconut source)

    @_coconut_tco  #73 (line in Coconut source)
    def start(config: SMTConfig) -> ProgramSolver:  #73 (line in Coconut source)
        _coconut_where_options_0 = _os.environ.get(f"{variable_name}_OPTIONS")  #82 (line in Coconut source)

        return _coconut_tail_call_of(ProgramSolver)(  #74 (line in Coconut source)
            _os.environ.get(variable_name, command), [  #75 (line in Coconut source)
                *(_coconut_where_options_0.split() if _coconut_where_options_0 is not None else arguments),  #77 (line in Coconut source)
                *config.extraArgs],  #78 (line in Coconut source)
            config.solverSetOptions)  #80 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"SMTConfig": lambda: SMTConfig, "ProgramSolver": lambda: ProgramSolver})  #73 (line in Coconut source)


    return SMTConfig(SMTSolver(name, start))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program)  #66 (line in Coconut source)


z3: SMTConfig = _program("Z3", "z3", ["-nw", "-in", "-smt2"])  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)
cvc4: SMTConfig = _program("CVC4", "cvc4", ["--lang", "smt", "--produce-models"])  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
cvc5: SMTConfig = _program("CVC5", "cvc5", ["--lang", "smt", "--produce-models"])  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
yices: SMTConfig = _program("Yices", "yices-smt2", [])  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
mathSAT: SMTConfig = _program("MathSAT", "mathsat", ["-input=smt2",])  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
boolector: SMTConfig = _program(  #92 (line in Coconut source)
    "Boolector", "boolector", ["--smt2", "-m", "--output-format=smt2"])  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
bitwuzla: SMTConfig = _program("Bitwuzla", "bitwuzla", ["--produce-models",])  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
openSMT: SMTConfig = _program("OpenSMT", "opensmt", [])  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _own(config: SMTConfig) -> OwnSolver:  #99 (line in Coconut source)
    return _coconut_tail_call_of(OwnSolver)(**({} if config.patience is None else {"effort": config.patience}))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_own)  #99 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _default(config: SMTConfig) -> T.Any:  #103 (line in Coconut source)
    return _coconut_tail_call_of(defaultSolver)(findZ3(_os.environ.get("SBV_Z3", "z3")))  #104 (line in Coconut source)


#: the prelude's own solver, and nothing else
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default)  #103 (line in Coconut source)


ownSolver: SMTConfig = SMTConfig(SMTSolver("Coconut", _own))  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)

#: defaultSMTCfg :: SMTConfig
#: -- the prelude's own solver, and Z3 for what that can't decide, if it's installed
defaultSMTCfg: SMTConfig = SMTConfig(SMTSolver("Default", _default))  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


# What's known while a problem is being described:


class Objective(_coconut.NamedTuple("Objective", [("name", 'str'), ("value", 'SBV[T.Any]'), ("smallest", 'bool')])):  #118 (line in Coconut source)
    """
    data Objective a
    -- something that should be as small, or as large, as possible
    """  #122 (line in Coconut source)


    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('name', 'value', 'smallest')  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        name: str  #118 (line in Coconut source)
        value: SBV[T.Any]  #118 (line in Coconut source)
        smallest: bool  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value, smallest,) = _coconut.data_field_getters(3)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value', 'smallest'))  #118 (line in Coconut source)

class State():  #125 (line in Coconut source)
    """The variables and constraints of a problem, and the solver once it's been asked something."""  #126 (line in Coconut source)

    def __init__(self, config: SMTConfig):  #128 (line in Coconut source)
        self.config = config  # NOQA (initialization)  #129 (line in Coconut source)
        self.inputs: T.List[(_coconut.typing.Tuple[str, SBV[T.Any]])] = []  # NOQA (initialization)  #130 (line in Coconut source)
        self.names: T.Set[str] = set()  # NOQA (initialization)  #131 (line in Coconut source)
        self.constraints: T.List[SBool] = []  # NOQA (initialization)  #132 (line in Coconut source)
        #: the constraints that are only assumed, so that a solver can say which are to blame
        self.named: T.List[(_coconut.typing.Tuple[str, SBool])] = []  # NOQA (initialization)  #134 (line in Coconut source)
        self.soft: T.List[(_coconut.typing.Tuple[SBool, Fraction])] = []  # NOQA (initialization)  #135 (line in Coconut source)
        self.objectives: T.List[Objective] = []  # NOQA (initialization)  #136 (line in Coconut source)
        self.solver: T.Any = None  # NOQA (initialization)  #137 (line in Coconut source)
        self.levels: T.List[(_coconut.typing.Tuple[int, int, int])] = []  # NOQA (initialization)  #138 (line in Coconut source)
        self.assumed: T.List[SBool] = []  # NOQA (initialization)  #139 (line in Coconut source)


    def name_for(self, name: _coconut.typing.Optional[str]) -> str:  #141 (line in Coconut source)
        """A name that nothing else has."""  #142 (line in Coconut source)
        wanted = (f"s{len(self.inputs)}" if name is None else name)  #143 (line in Coconut source)
        free_name = wanted if wanted not in self.names else next(  #144 (line in Coconut source)
            (f"{wanted}_{i}" for i in count(1) if f"{wanted}_{i}" not in self.names))  #145 (line in Coconut source)
        self.names.add(free_name)  # NOQA (a problem's state)  #147 (line in Coconut source)
        return free_name  #148 (line in Coconut source)


    def new(self, kind: Kind, name: _coconut.typing.Optional[str]) -> SBV[T.Any]:  #150 (line in Coconut source)
        """A new variable."""  #151 (line in Coconut source)
        known = self.name_for(name)  #152 (line in Coconut source)
        x = variable(kind, known)  #153 (line in Coconut source)
        self.inputs.append((known, x))  # NOQA (a problem's state)  #154 (line in Coconut source)
        return x  #155 (line in Coconut source)


    def require(self, x: SBool) -> None:  #157 (line in Coconut source)
        self.constraints.append(x)  # NOQA (a problem's state)  #158 (line in Coconut source)
        if self.solver is not None:  #159 (line in Coconut source)
            self.solver.constrain(x)  #160 (line in Coconut source)


    def started(self) -> T.Any:  #162 (line in Coconut source)
        """The solver, which knows all constraints."""  #163 (line in Coconut source)
        if self.solver is None:  #164 (line in Coconut source)
            self.solver = self.config.solver.start(self.config)  # NOQA (a problem's state)  #165 (line in Coconut source)
            consume(map(self.solver.constrain, self.constraints))  #166 (line in Coconut source)
        return self.solver  #167 (line in Coconut source)


    @_coconut_tco  # NOQA (it's never changed)  #169 (line in Coconut source)
    def check(self, assumed: T.List[SBool]=[]) -> str:  # NOQA (it's never changed)  #169 (line in Coconut source)
        """Whether the constraints can be true, with as much of the soft ones as possible."""  #170 (line in Coconut source)
        solver = self.started()  #171 (line in Coconut source)
        self.assumed = [*(x for _, x in self.named), *assumed]  # NOQA (a problem's state)  #172 (line in Coconut source)
        if not self.soft or self.assumed:  #173 (line in Coconut source)
            return _coconut_tail_call_of(solver.check)(self.assumed)  #174 (line in Coconut source)
        best = solver.maximize(reduce((_coconut.operator.add), [  #175 (line in Coconut source)
            choose(x, literalOf(KReal(), weight), literalOf(KReal(), 0))  #176 (line in Coconut source)
            for x, weight in self.soft]))  #177 (line in Coconut source)
        return "unsat" if best is None else "sat"  #179 (line in Coconut source)


    def model(self) -> Model:  #181 (line in Coconut source)
        return self.started().found  #181 (line in Coconut source)


    def push(self) -> None:  #183 (line in Coconut source)
        self.started().push()  #184 (line in Coconut source)
        self.levels.append((len(self.constraints), len(self.named), len(self.soft)))  # NOQA (a problem's state)  #185 (line in Coconut source)


    def pop(self) -> None:  #189 (line in Coconut source)
        self.started().pop()  #190 (line in Coconut source)
        (facts, named, soft) = self.levels.pop()  # NOQA (a problem's state)  #191 (line in Coconut source)
        self.constraints = self.constraints[:facts]  # NOQA (a problem's state)  #192 (line in Coconut source)
        self.named = self.named[:named]  # NOQA (a problem's state)  #193 (line in Coconut source)
        self.soft = self.soft[:soft]  # NOQA (a problem's state)  #194 (line in Coconut source)


    @_coconut_tco  #196 (line in Coconut source)
    def everything(self) -> T.List[SBV[T.Any]]:  #196 (line in Coconut source)
        """All that the problem is made of."""  #197 (line in Coconut source)
        return _coconut_tail_call_of(inOrder)([  #198 (line in Coconut source)
            *self.constraints,  #199 (line in Coconut source)
            *(x for _, x in self.named),  #200 (line in Coconut source)
            *(x for x, _ in self.soft),  #201 (line in Coconut source)
            *(x.value for x in self.objectives)])  #202 (line in Coconut source)


    # The monad:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #198 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #209 (line in Coconut source)
if TYPE_CHECKING:  #209 (line in Coconut source)
    class _coconut_data_fields_Symbolic(_coconut.typing.Tuple['ReaderT[State, IO, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #209 (line in Coconut source)
        __match_args__ = ('unSymbolic',)  #209 (line in Coconut source)
        def __new__(cls, unSymbolic: 'ReaderT[State, IO, _coconut_typevar_A_0]'):  #209 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #209 (line in Coconut source)
        @_coconut.property  #209 (line in Coconut source)
        def unSymbolic(self) -> 'ReaderT[State, IO, _coconut_typevar_A_0]':  #209 (line in Coconut source)
            raise _coconut.NotImplementedError()  #209 (line in Coconut source)
else:  #209 (line in Coconut source)
    class _coconut_data_fields_Symbolic(_coconut.NamedTuple("Symbolic", [("unSymbolic", 'ReaderT[State, IO, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #209 (line in Coconut source)
        __slots__ = ()  #209 (line in Coconut source)
class Symbolic(_coconut_data_fields_Symbolic[_coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #209 (line in Coconut source)
    """
    type Symbolic = SymbolicT IO
    -- the description of a problem: IO that can also make variables and say what's true of them
    """  #213 (line in Coconut source)

    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('unSymbolic',)  #209 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        unSymbolic: ReaderT[State, IO, _coconut_typevar_A_0]  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSymbolic,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #209 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #209 (line in Coconut source)
        __iter_getitem__ = None  #209 (line in Coconut source)

    def __repr__(self) -> str:  #215 (line in Coconut source)
        return "<Symbolic>"  #215 (line in Coconut source)


    #: type Query = QueryT IO
    #: -- an action that asks the solver something, which is also part of a problem's description

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSymbolic',))  #215 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #220 (line in Coconut source)
if TYPE_CHECKING:  #220 (line in Coconut source)
    Query = _coconut.TypeAliasType("Query", 'Symbolic[_coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    Query = _coconut_type_alias('Query', 'Symbolic[_coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #220 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #223 (line in Coconut source)

def withState(func: _coconut.typing.Callable[[State], _coconut_typevar_A_2]) -> Symbolic[_coconut_typevar_A_2]:  #223 (line in Coconut source)
    """Something that's done with a problem's state."""  #224 (line in Coconut source)
    return Symbolic(ReaderT(lambda state: IO(lambda: func(state))))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withState)  #223 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def runSymbolic(state: State, m: Symbolic[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #228 (line in Coconut source)
    """Run a description, which adds to a problem."""  #229 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(Symbolic.resolve(m).unSymbolic, state)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSymbolic)  #228 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #233 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def runSMTWith(config: SMTConfig, m: Symbolic[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #233 (line in Coconut source)
    """
    runSMTWith :: MonadIO m => SMTConfig -> SymbolicT m a -> m a
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: State(config)).__bind__)(lambda state: runSymbolic(state, m))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSMTWith)  #233 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #240 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def runSMT(m: Symbolic[_coconut_typevar_A_5]) -> IO[_coconut_typevar_A_5]:  #240 (line in Coconut source)
    """
    runSMT :: MonadIO m => SymbolicT m a -> m a
    -- run a description that asks its questions itself
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(runSMTWith)(defaultSMTCfg, m)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSMT)  #240 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #251 (line in Coconut source)
def io(action: IO[_coconut_typevar_A_6]) -> Symbolic[_coconut_typevar_A_6]:  #248 (line in Coconut source)
    """
    io :: IO a -> Query a
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(Symbolic.resolve)(liftIO(action))  #252 (line in Coconut source)


# Variables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(io)  #248 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def free(tp: TypeForm[_coconut_typevar_A_7], name: str) -> Symbolic[SBV[_coconut_typevar_A_7]]:  #258 (line in Coconut source)
    """
    free :: SymVal a => String -> Symbolic (SBV a)
    -- a variable, whose type comes first
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(withState)(_coconut.operator.methodcaller("new", kindOfType(tp), name))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(free)  #258 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def free_(tp: TypeForm[_coconut_typevar_A_8]) -> Symbolic[SBV[_coconut_typevar_A_8]]:  #266 (line in Coconut source)
    """
    free_ :: SymVal a => Symbolic (SBV a)
    -- a variable that gets a name of its own, such as s0
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(withState)(_coconut.operator.methodcaller("new", kindOfType(tp), None))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(free_)  #266 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #277 (line in Coconut source)
def symbolics(tp: TypeForm[_coconut_typevar_A_9], names: _coconut.typing.Iterable[str]) -> Symbolic[T.List[SBV[_coconut_typevar_A_9]]]:  #274 (line in Coconut source)
    """
    symbolics :: SymVal a => [String] -> Symbolic [SBV a]
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(withState)(lambda state: [state.new(kindOfType(tp), name) for name in names])  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbolics)  #274 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #281 (line in Coconut source)

@_coconut_tco  #284 (line in Coconut source)
def mkFreeVars(tp: TypeForm[_coconut_typevar_A_10], n: int) -> Symbolic[T.List[SBV[_coconut_typevar_A_10]]]:  #281 (line in Coconut source)
    """
    mkFreeVars :: SymVal a => Int -> Symbolic [SBV a]
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(withState)(lambda state: [state.new(kindOfType(tp), None) for _ in range(n)])  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFreeVars)  #281 (line in Coconut source)


if TYPE_CHECKING:  #288 (line in Coconut source)
    SWord8 = _coconut.TypeAliasType("SWord8", 'SBV[Word8]')  # type: _coconut.typing.TypeAlias  #288 (line in Coconut source)
else:  #288 (line in Coconut source)
    SWord8 = _coconut_type_alias('SWord8', 'SBV[Word8]', _coconut.globals())  #288 (line in Coconut source)

if TYPE_CHECKING:  #289 (line in Coconut source)
    SWord16 = _coconut.TypeAliasType("SWord16", 'SBV[Word16]')  # type: _coconut.typing.TypeAlias  #289 (line in Coconut source)
else:  #289 (line in Coconut source)
    SWord16 = _coconut_type_alias('SWord16', 'SBV[Word16]', _coconut.globals())  #289 (line in Coconut source)

if TYPE_CHECKING:  #290 (line in Coconut source)
    SWord32 = _coconut.TypeAliasType("SWord32", 'SBV[Word32]')  # type: _coconut.typing.TypeAlias  #290 (line in Coconut source)
else:  #290 (line in Coconut source)
    SWord32 = _coconut_type_alias('SWord32', 'SBV[Word32]', _coconut.globals())  #290 (line in Coconut source)

if TYPE_CHECKING:  #291 (line in Coconut source)
    SWord64 = _coconut.TypeAliasType("SWord64", 'SBV[Word64]')  # type: _coconut.typing.TypeAlias  #291 (line in Coconut source)
else:  #291 (line in Coconut source)
    SWord64 = _coconut_type_alias('SWord64', 'SBV[Word64]', _coconut.globals())  #291 (line in Coconut source)

if TYPE_CHECKING:  #292 (line in Coconut source)
    SInt8 = _coconut.TypeAliasType("SInt8", 'SBV[Int8]')  # type: _coconut.typing.TypeAlias  #292 (line in Coconut source)
else:  #292 (line in Coconut source)
    SInt8 = _coconut_type_alias('SInt8', 'SBV[Int8]', _coconut.globals())  #292 (line in Coconut source)

if TYPE_CHECKING:  #293 (line in Coconut source)
    SInt16 = _coconut.TypeAliasType("SInt16", 'SBV[Int16]')  # type: _coconut.typing.TypeAlias  #293 (line in Coconut source)
else:  #293 (line in Coconut source)
    SInt16 = _coconut_type_alias('SInt16', 'SBV[Int16]', _coconut.globals())  #293 (line in Coconut source)

if TYPE_CHECKING:  #294 (line in Coconut source)
    SInt32 = _coconut.TypeAliasType("SInt32", 'SBV[Int32]')  # type: _coconut.typing.TypeAlias  #294 (line in Coconut source)
else:  #294 (line in Coconut source)
    SInt32 = _coconut_type_alias('SInt32', 'SBV[Int32]', _coconut.globals())  #294 (line in Coconut source)

if TYPE_CHECKING:  #295 (line in Coconut source)
    SInt64 = _coconut.TypeAliasType("SInt64", 'SBV[Int64]')  # type: _coconut.typing.TypeAlias  #295 (line in Coconut source)
else:  #295 (line in Coconut source)
    SInt64 = _coconut_type_alias('SInt64', 'SBV[Int64]', _coconut.globals())  #295 (line in Coconut source)

if TYPE_CHECKING:  #296 (line in Coconut source)
    SInteger = _coconut.TypeAliasType("SInteger", 'SBV[int]')  # type: _coconut.typing.TypeAlias  #296 (line in Coconut source)
else:  #296 (line in Coconut source)
    SInteger = _coconut_type_alias('SInteger', 'SBV[int]', _coconut.globals())  #296 (line in Coconut source)

if TYPE_CHECKING:  #297 (line in Coconut source)
    SReal = _coconut.TypeAliasType("SReal", 'SBV[Fraction]')  # type: _coconut.typing.TypeAlias  #297 (line in Coconut source)
else:  #297 (line in Coconut source)
    SReal = _coconut_type_alias('SReal', 'SBV[Fraction]', _coconut.globals())  #297 (line in Coconut source)

if TYPE_CHECKING:  #298 (line in Coconut source)
    SFloat = _coconut.TypeAliasType("SFloat", 'SBV[Float]')  # type: _coconut.typing.TypeAlias  #298 (line in Coconut source)
else:  #298 (line in Coconut source)
    SFloat = _coconut_type_alias('SFloat', 'SBV[Float]', _coconut.globals())  #298 (line in Coconut source)

if TYPE_CHECKING:  #299 (line in Coconut source)
    SDouble = _coconut.TypeAliasType("SDouble", 'SBV[float]')  # type: _coconut.typing.TypeAlias  #299 (line in Coconut source)
else:  #299 (line in Coconut source)
    SDouble = _coconut_type_alias('SDouble', 'SBV[float]', _coconut.globals())  #299 (line in Coconut source)

if TYPE_CHECKING:  #300 (line in Coconut source)
    SChar = _coconut.TypeAliasType("SChar", 'SBV[Char]')  # type: _coconut.typing.TypeAlias  #300 (line in Coconut source)
else:  #300 (line in Coconut source)
    SChar = _coconut_type_alias('SChar', 'SBV[Char]', _coconut.globals())  #300 (line in Coconut source)

if TYPE_CHECKING:  #301 (line in Coconut source)
    SString = _coconut.TypeAliasType("SString", 'SBV[str]')  # type: _coconut.typing.TypeAlias  #301 (line in Coconut source)
else:  #301 (line in Coconut source)
    SString = _coconut_type_alias('SString', 'SBV[str]', _coconut.globals())  #301 (line in Coconut source)

_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #302 (line in Coconut source)
if TYPE_CHECKING:  #302 (line in Coconut source)
    SList = _coconut.TypeAliasType("SList", 'SBV[T.List[_coconut_typevar_A_11]]', type_params=(_coconut_typevar_A_11,))  # type: _coconut.typing.TypeAlias  #302 (line in Coconut source)
else:  #302 (line in Coconut source)
    SList = _coconut_type_alias('SList', 'SBV[T.List[_coconut_typevar_A_11]]', _coconut.globals(), None, None, (_coconut_typevar_A_11,))  #302 (line in Coconut source)

_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #303 (line in Coconut source)
if TYPE_CHECKING:  #303 (line in Coconut source)
    SSet = _coconut.TypeAliasType("SSet", 'SBV[T.Set[_coconut_typevar_A_12]]', type_params=(_coconut_typevar_A_12,))  # type: _coconut.typing.TypeAlias  #303 (line in Coconut source)
else:  #303 (line in Coconut source)
    SSet = _coconut_type_alias('SSet', 'SBV[T.Set[_coconut_typevar_A_12]]', _coconut.globals(), None, None, (_coconut_typevar_A_12,))  #303 (line in Coconut source)

_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #304 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #304 (line in Coconut source)
if TYPE_CHECKING:  #304 (line in Coconut source)
    SArray = _coconut.TypeAliasType("SArray", 'SBV[ArrayOf[_coconut_typevar_K_0, _coconut_typevar_V_0]]', type_params=(_coconut_typevar_K_0, _coconut_typevar_V_0,))  # type: _coconut.typing.TypeAlias  #304 (line in Coconut source)
else:  #304 (line in Coconut source)
    SArray = _coconut_type_alias('SArray', 'SBV[ArrayOf[_coconut_typevar_K_0, _coconut_typevar_V_0]]', _coconut.globals(), None, None, (_coconut_typevar_K_0, _coconut_typevar_V_0,))  #304 (line in Coconut source)



@_coconut_tco  #307 (line in Coconut source)
def sBool(name: str) -> Symbolic[SBool]:  #307 (line in Coconut source)
    return _coconut_tail_call_of(free)(bool, name)  #307 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sBool)  #307 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def sWord8(name: str) -> Symbolic[SWord8]:  #308 (line in Coconut source)
    return _coconut_tail_call_of(free)(Word8, name)  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sWord8)  #308 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def sWord16(name: str) -> Symbolic[SWord16]:  #309 (line in Coconut source)
    return _coconut_tail_call_of(free)(Word16, name)  #309 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sWord16)  #309 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def sWord32(name: str) -> Symbolic[SWord32]:  #310 (line in Coconut source)
    return _coconut_tail_call_of(free)(Word32, name)  #310 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sWord32)  #310 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def sWord64(name: str) -> Symbolic[SWord64]:  #311 (line in Coconut source)
    return _coconut_tail_call_of(free)(Word64, name)  #311 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sWord64)  #311 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def sInt8(name: str) -> Symbolic[SInt8]:  #312 (line in Coconut source)
    return _coconut_tail_call_of(free)(Int8, name)  #312 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sInt8)  #312 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def sInt16(name: str) -> Symbolic[SInt16]:  #313 (line in Coconut source)
    return _coconut_tail_call_of(free)(Int16, name)  #313 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sInt16)  #313 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def sInt32(name: str) -> Symbolic[SInt32]:  #314 (line in Coconut source)
    return _coconut_tail_call_of(free)(Int32, name)  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sInt32)  #314 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def sInt64(name: str) -> Symbolic[SInt64]:  #315 (line in Coconut source)
    return _coconut_tail_call_of(free)(Int64, name)  #315 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sInt64)  #315 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def sInteger(name: str) -> Symbolic[SInteger]:  #316 (line in Coconut source)
    return _coconut_tail_call_of(free)(int, name)  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sInteger)  #316 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def sReal(name: str) -> Symbolic[SReal]:  #317 (line in Coconut source)
    return _coconut_tail_call_of(free)(Fraction, name)  #317 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sReal)  #317 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def sFloat(name: str) -> Symbolic[SFloat]:  #318 (line in Coconut source)
    return _coconut_tail_call_of(free)(Float, name)  #318 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sFloat)  #318 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def sDouble(name: str) -> Symbolic[SDouble]:  #319 (line in Coconut source)
    return _coconut_tail_call_of(free)(float, name)  #319 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sDouble)  #319 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def sChar(name: str) -> Symbolic[SChar]:  #320 (line in Coconut source)
    return _coconut_tail_call_of(free)(Char, name)  #320 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sChar)  #320 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def sString(name: str) -> Symbolic[SString]:  #321 (line in Coconut source)
    return _coconut_tail_call_of(free)(str, name)  #321 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sString)  #321 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def sBools(names: _coconut.typing.Iterable[str]) -> Symbolic[T.List[SBool]]:  #323 (line in Coconut source)
    return _coconut_tail_call_of(symbolics)(bool, names)  #323 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sBools)  #323 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def sWord8s(names: _coconut.typing.Iterable[str]) -> Symbolic[T.List[SWord8]]:  #324 (line in Coconut source)
    return _coconut_tail_call_of(symbolics)(Word8, names)  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sWord8s)  #324 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def sWord16s(names: _coconut.typing.Iterable[str]) -> Symbolic[T.List[SWord16]]:  #325 (line in Coconut source)
    return _coconut_tail_call_of(symbolics)(Word16, names)  #325 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sWord16s)  #325 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def sWord32s(names: _coconut.typing.Iterable[str]) -> Symbolic[T.List[SWord32]]:  #326 (line in Coconut source)
    return _coconut_tail_call_of(symbolics)(Word32, names)  #326 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sWord32s)  #326 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def sWord64s(names: _coconut.typing.Iterable[str]) -> Symbolic[T.List[SWord64]]:  #327 (line in Coconut source)
    return _coconut_tail_call_of(symbolics)(Word64, names)  #327 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sWord64s)  #327 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def sInt8s(names: _coconut.typing.Iterable[str]) -> Symbolic[T.List[SInt8]]:  #328 (line in Coconut source)
    return _coconut_tail_call_of(symbolics)(Int8, names)  #328 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sInt8s)  #328 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def sInt16s(names: _coconut.typing.Iterable[str]) -> Symbolic[T.List[SInt16]]:  #329 (line in Coconut source)
    return _coconut_tail_call_of(symbolics)(Int16, names)  #329 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sInt16s)  #329 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def sInt32s(names: _coconut.typing.Iterable[str]) -> Symbolic[T.List[SInt32]]:  #330 (line in Coconut source)
    return _coconut_tail_call_of(symbolics)(Int32, names)  #330 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sInt32s)  #330 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def sInt64s(names: _coconut.typing.Iterable[str]) -> Symbolic[T.List[SInt64]]:  #331 (line in Coconut source)
    return _coconut_tail_call_of(symbolics)(Int64, names)  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sInt64s)  #331 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def sIntegers(names: _coconut.typing.Iterable[str]) -> Symbolic[T.List[SInteger]]:  #332 (line in Coconut source)
    return _coconut_tail_call_of(symbolics)(int, names)  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sIntegers)  #332 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def sReals(names: _coconut.typing.Iterable[str]) -> Symbolic[T.List[SReal]]:  #333 (line in Coconut source)
    return _coconut_tail_call_of(symbolics)(Fraction, names)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sReals)  #333 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def sWord(size: int, name: str) -> Symbolic[SBV[T.Any]]:  #336 (line in Coconut source)
    """
    sWord :: KnownNat n => String -> Symbolic (SWord n)
    -- a word of any size, which comes first
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(withState)(_coconut.operator.methodcaller("new", KBounded(False, size), name))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sWord)  #336 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def sInt(size: int, name: str) -> Symbolic[SBV[T.Any]]:  #344 (line in Coconut source)
    """
    sInt :: KnownNat n => String -> Symbolic (SInt n)
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(withState)(_coconut.operator.methodcaller("new", KBounded(True, size), name))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sInt)  #344 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def sList(tp: TypeForm[_coconut_typevar_A_13], name: str) -> Symbolic[SList[_coconut_typevar_A_13]]:  #351 (line in Coconut source)
    """
    sList :: SymVal a => String -> Symbolic (SList a)
    """  #354 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[tp]  #355 (line in Coconut source)
    return _coconut_tail_call_of(withState)(_coconut.operator.methodcaller("new", kindOfType(T.cast(T.Any, _coconut.Annotated['_coconut.typing.Sequence[tp]', _coconut_type_expr_0])), name))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sList)  #351 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #358 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def sSet(tp: TypeForm[_coconut_typevar_A_14], name: str) -> Symbolic[SSet[_coconut_typevar_A_14]]:  #358 (line in Coconut source)
    """
    sSet :: (Ord a, SymVal a) => String -> Symbolic (SSet a)
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(withState)(_coconut.operator.methodcaller("new", kindOfType(T.cast(T.Any, frozenset)[tp]), name))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sSet)  #358 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #365 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #365 (line in Coconut source)

@_coconut_tco  #372 (line in Coconut source)
def sArray(  #365 (line in Coconut source)
    key: TypeForm[_coconut_typevar_K_1],  #366 (line in Coconut source)
    value: TypeForm[_coconut_typevar_V_1],  #367 (line in Coconut source)
    name: str  #368 (line in Coconut source)
    ) -> Symbolic[SArray[_coconut_typevar_K_1, _coconut_typevar_V_1]]:  #369 (line in Coconut source)
    """
    sArray :: (SymVal a, SymVal b) => String -> Symbolic (SArray a b)
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(withState)(_coconut.operator.methodcaller("new", kindOfType(T.cast(T.Any, ArrayOf)[key, value]), name))  #373 (line in Coconut source)


# What's true:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sArray)  #365 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def constrain(x: Condition) -> Symbolic[Unit]:  #379 (line in Coconut source)
    """
    constrain :: QuantifiedBool a => a -> Symbolic ()
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(withState)(lambda state: (() if (__coconut_none_coalesce_0__ := state.require(condition(x))) is None else __coconut_none_coalesce_0__))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constrain)  #379 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def solve(xs: _coconut.typing.Iterable[Condition]) -> Symbolic[SBool]:  #386 (line in Coconut source)
    """
    solve :: [SBool] -> Symbolic SBool
    -- a problem's last line, with a list of what has to be true
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(withState)(const(sAnd(xs)))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solve)  #386 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def namedConstraint(name: str, x: Condition) -> Symbolic[Unit]:  #394 (line in Coconut source)
    """
    namedConstraint :: QuantifiedBool a => String -> a -> Symbolic ()
    -- a constraint that getUnsatCore can blame
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(withState)(lambda state: (() if (__coconut_none_coalesce_1__ := state.named.append((name, condition(x)))) is None else __coconut_none_coalesce_1__))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedConstraint)  #394 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def softConstrain(x: Condition, weight: _coconut.typing.Union[int, Fraction]=1) -> Symbolic[Unit]:  #402 (line in Coconut source)
    """
    softConstrain :: QuantifiedBool a => a -> Symbolic ()
    -- something that had better be true, if that's possible
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(withState)(lambda state: (() if (__coconut_none_coalesce_2__ := state.soft.append((condition(x), Fraction(weight)))) is None else __coconut_none_coalesce_2__))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(softConstrain)  #402 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def minimize(name: str, x: SBV[T.Any]) -> Symbolic[Unit]:  #410 (line in Coconut source)
    """
    minimize :: Metric a => String -> SBV a -> Symbolic ()
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(withState)(lambda state: (() if (__coconut_none_coalesce_3__ := state.objectives.append(Objective(name, x, True))) is None else __coconut_none_coalesce_3__))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimize)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def maximize(name: str, x: SBV[T.Any]) -> Symbolic[Unit]:  #417 (line in Coconut source)
    """
    maximize :: Metric a => String -> SBV a -> Symbolic ()
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(withState)(lambda state: (() if (__coconut_none_coalesce_4__ := state.objectives.append(Objective(name, x, False))) is None else __coconut_none_coalesce_4__))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximize)  #417 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def assertWithPenalty(  #424 (line in Coconut source)
    name: str,  #425 (line in Coconut source)
    x: Condition,  #426 (line in Coconut source)
    penalty: _coconut.typing.Union[int, Fraction]=1  #427 (line in Coconut source)
    ) -> Symbolic[Unit]:  #428 (line in Coconut source)
    """
    assertWithPenalty :: String -> SBool -> Penalty -> Symbolic ()
    -- something that costs as much as the penalty if it isn't true. What's asserted with the same
    --  name is added up, and the sum is minimized
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(withState)(_coconut_partial(_add_penalty, name, condition(x), penalty))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertWithPenalty)  #424 (line in Coconut source)


def _add_penalty(name: str, x: SBool, penalty: _coconut.typing.Union[int, Fraction], state: State) -> Unit:  #437 (line in Coconut source)
    zero = literalOf(KReal(), 0)  #438 (line in Coconut source)
    cost = choose(x, zero, literalOf(KReal(), penalty))  #439 (line in Coconut source)
    places = [i for i, y in enumerate(state.objectives) if y.name == name]  #440 (line in Coconut source)
    if places:  #441 (line in Coconut source)
        state.objectives[places[0]] = Objective(name, state.objectives[places[0]].value + cost, True)  # NOQA (a problem's state)  #442 (line in Coconut source)
    else:  #445 (line in Coconut source)
        state.objectives.append(Objective(name, cost, True))  # NOQA (a problem's state)  #446 (line in Coconut source)
    return ()  #447 (line in Coconut source)


# Problems:


#: type Goal
#: -- what can be proved or solved: a condition, a description of a problem that gives one (or only
#: --  has constraints), or a function from symbolic values to either, whose parameters' annotations
#: --  say what they are: def (x: SInteger, y: SInteger) => x + y == y + x
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_penalty)  #437 (line in Coconut source)


if TYPE_CHECKING:  #457 (line in Coconut source)
    Goal = _coconut.TypeAliasType("Goal", 'T.Any')  # type: _coconut.typing.TypeAlias  #457 (line in Coconut source)
else:  #457 (line in Coconut source)
    Goal = _coconut_type_alias('Goal', 'T.Any', _coconut.globals())  #457 (line in Coconut source)



@_coconut_tco  #460 (line in Coconut source)
def problem(goal: Goal) -> Symbolic[SBool]:  #460 (line in Coconut source)
    """A goal as the description of a problem."""  #461 (line in Coconut source)
    return _coconut_tail_call_of(described(goal).__fmap__)(  #462 (line in Coconut source)
        _wanted)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(problem)  #460 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def _wanted(x: T.Any) -> SBool:  #467 (line in Coconut source)
    """What has to be true: nothing more if there are only constraints."""  #468 (line in Coconut source)
    return _coconut_tail_call_of(condition)(True if (_coconut.isinstance)(x, tuple) and not x else T.cast(T.Any, x))  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanted)  #467 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def described(goal: Goal) -> Symbolic[T.Any]:  #472 (line in Coconut source)
    """The same, for goals that give anything."""  #473 (line in Coconut source)
    if (isinstance)(goal, (SBV, bool)):  #474 (line in Coconut source)
        return _coconut_tail_call_of(withState)(const(goal))  #475 (line in Coconut source)
    if callable(goal) and not (_coconut.isinstance)(goal, tuple):  #476 (line in Coconut source)
        kinds = kindsOfArguments(goal)  #477 (line in Coconut source)
        return _coconut_tail_call_of(withState(  #478 (line in Coconut source)
            lambda state: [state.new(kind, None) for kind in kinds]  #479 (line in Coconut source)
            ).__bind__)(lambda xs: described(goal(*xs)))  #480 (line in Coconut source)
    if (isinstance)(goal, (tuple, Monadic)) and type(goal) is not tuple:  #481 (line in Coconut source)
        return _coconut_tail_call_of(Symbolic.resolve)(goal)  #481 (line in Coconut source)
    return _coconut_tail_call_of(withState)(const(goal))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(described)  #472 (line in Coconut source)


def kindsOfArguments(func: T.Any) -> T.List[Kind]:  #486 (line in Coconut source)
    """What kinds of symbolic values a function wants."""  #487 (line in Coconut source)
    names = [  #488 (line in Coconut source)
        name for name, x in _signature(func).parameters.items() if x.default is x.empty]  #489 (line in Coconut source)
    annotations = T.get_type_hints(func)  #491 (line in Coconut source)
    missing = [name for name in names if name not in annotations]  #492 (line in Coconut source)
    if missing:  #493 (line in Coconut source)
        raise SBVTypeError(  #494 (line in Coconut source)
            f"the parameter {missing[0]} needs an annotation, such as {missing[0]}: SInteger")  #495 (line in Coconut source)
    return [_kind_inside(annotations[name]) for name in names]  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kindsOfArguments)  #486 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def _kind_inside(tp: T.Any) -> Kind:  #500 (line in Coconut source)
    origin, args = type_parts(tp)  #501 (line in Coconut source)
    if origin is not SBV:  #502 (line in Coconut source)
        raise SBVTypeError(f"{tp} isn't the type of a symbolic value, such as SBV[int]")  #503 (line in Coconut source)
    return _coconut_tail_call_of(kindOfType)(args[0])  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind_inside)  #500 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def metricOf(x: SBV[T.Any]) -> SBV[T.Any]:  #507 (line in Coconut source)
    """A number that says how large something is: itself, or an enumeration's place in the type."""  #508 (line in Coconut source)
    if (isinstance)(x.kind, (KBounded, KUnbounded, KReal)):  #509 (line in Coconut source)
        return x  #509 (line in Coconut source)
    return _coconut_tail_call_of(_place_of)(  #509 (line in Coconut source)
        x, list(enumerate(constructors(x.kind))))  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metricOf)  #507 (line in Coconut source)


def _place_of(x: SBV[T.Any], places: T.List[(_coconut.typing.Tuple[int, T.Any])]) -> SBV[T.Any]:  #514 (line in Coconut source)
    return reduce(  #514 (line in Coconut source)
        lambda rest, item: choose(  #515 (line in Coconut source)
            x == item[1].make, literalOf(KBounded(False, 8), item[0]), rest),  #516 (line in Coconut source)
        places[:-1][::-1],  #518 (line in Coconut source)
        literalOf(KBounded(False, 8), places[-1][0]))  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place_of)  #514 (line in Coconut source)


__all__ = [  #523 (line in Coconut source)
    "assertWithPenalty",  #524 (line in Coconut source)
    "bitwuzla",  #525 (line in Coconut source)
    "boolector",  #526 (line in Coconut source)
    "constrain",  #527 (line in Coconut source)
    "cvc4",  #528 (line in Coconut source)
    "cvc5",  #529 (line in Coconut source)
    "defaultSMTCfg",  #530 (line in Coconut source)
    "described",  #531 (line in Coconut source)
    "free",  #532 (line in Coconut source)
    "free_",  #533 (line in Coconut source)
    "Goal",  #534 (line in Coconut source)
    "io",  #535 (line in Coconut source)
    "kindsOfArguments",  #536 (line in Coconut source)
    "mathSAT",  #537 (line in Coconut source)
    "maximize",  #538 (line in Coconut source)
    "metricOf",  #539 (line in Coconut source)
    "minimize",  #540 (line in Coconut source)
    "mkFreeVars",  #541 (line in Coconut source)
    "namedConstraint",  #542 (line in Coconut source)
    "Objective",  #543 (line in Coconut source)
    "openSMT",  #544 (line in Coconut source)
    "ownSolver",  #545 (line in Coconut source)
    "problem",  #546 (line in Coconut source)
    "Query",  #547 (line in Coconut source)
    "runSMT",  #548 (line in Coconut source)
    "runSMTWith",  #549 (line in Coconut source)
    "runSymbolic",  #550 (line in Coconut source)
    "SArray",  #551 (line in Coconut source)
    "sArray",  #552 (line in Coconut source)
    "sBool",  #553 (line in Coconut source)
    "sBools",  #554 (line in Coconut source)
    "SChar",  #555 (line in Coconut source)
    "sChar",  #556 (line in Coconut source)
    "sDouble",  #557 (line in Coconut source)
    "SDouble",  #558 (line in Coconut source)
    "SFloat",  #559 (line in Coconut source)
    "sFloat",  #560 (line in Coconut source)
    "sInt",  #561 (line in Coconut source)
    "SInt16",  #562 (line in Coconut source)
    "sInt16",  #563 (line in Coconut source)
    "sInt16s",  #564 (line in Coconut source)
    "sInt32",  #565 (line in Coconut source)
    "SInt32",  #566 (line in Coconut source)
    "sInt32s",  #567 (line in Coconut source)
    "SInt64",  #568 (line in Coconut source)
    "sInt64",  #569 (line in Coconut source)
    "sInt64s",  #570 (line in Coconut source)
    "SInt8",  #571 (line in Coconut source)
    "sInt8",  #572 (line in Coconut source)
    "sInt8s",  #573 (line in Coconut source)
    "SInteger",  #574 (line in Coconut source)
    "sInteger",  #575 (line in Coconut source)
    "sIntegers",  #576 (line in Coconut source)
    "sList",  #577 (line in Coconut source)
    "SList",  #578 (line in Coconut source)
    "SMTConfig",  #579 (line in Coconut source)
    "SMTSolver",  #580 (line in Coconut source)
    "softConstrain",  #581 (line in Coconut source)
    "solve",  #582 (line in Coconut source)
    "SReal",  #583 (line in Coconut source)
    "sReal",  #584 (line in Coconut source)
    "sReals",  #585 (line in Coconut source)
    "SSet",  #586 (line in Coconut source)
    "sSet",  #587 (line in Coconut source)
    "sString",  #588 (line in Coconut source)
    "SString",  #589 (line in Coconut source)
    "State",  #590 (line in Coconut source)
    "sWord",  #591 (line in Coconut source)
    "SWord16",  #592 (line in Coconut source)
    "sWord16",  #593 (line in Coconut source)
    "sWord16s",  #594 (line in Coconut source)
    "sWord32",  #595 (line in Coconut source)
    "SWord32",  #596 (line in Coconut source)
    "sWord32s",  #597 (line in Coconut source)
    "sWord64",  #598 (line in Coconut source)
    "SWord64",  #599 (line in Coconut source)
    "sWord64s",  #600 (line in Coconut source)
    "SWord8",  #601 (line in Coconut source)
    "sWord8",  #602 (line in Coconut source)
    "sWord8s",  #603 (line in Coconut source)
    "Symbolic",  #604 (line in Coconut source)
    "symbolics",  #605 (line in Coconut source)
    "withState",  #606 (line in Coconut source)
    "yices",  #607 (line in Coconut source)
    "z3"]  #608 (line in Coconut source)
