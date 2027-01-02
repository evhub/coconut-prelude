#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x677291a4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/StateMachine/Parallel.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.StateMachine.Parallel: running commands in several threads at once. A
history of what they did is right if there's an order in which the commands
could have been done, one at a time, each between when it was called and when it returned, in
which every postcondition holds (it's linearisable). Otherwise there's a race.

Haskell has functions for two threads and others for any number, such as
runParallelCommands and runNParallelCommands. Here they're the same.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.show import show  #16 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Control.Concurrent.Async import forConcurrently  #18 (line in Coconut source)
from prelude.Data.Tree import Node  #19 (line in Coconut source)
from prelude.Test.QuickCheck import conjoin  #20 (line in Coconut source)
from prelude.Test.QuickCheck import cover  #20 (line in Coconut source)
from prelude.Test.QuickCheck import forAllShrinkShow  #20 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #20 (line in Coconut source)
from prelude.Test.QuickCheck import Property  #20 (line in Coconut source)
from prelude.Test.QuickCheck import tabulate  #20 (line in Coconut source)
from prelude.Test.QuickCheck.Monadic import PropertyM  #23 (line in Coconut source)
from prelude.Test.QuickCheck.Monadic import run  #23 (line in Coconut source)
from prelude.Test.StateMachine.BoxDrawer import Close  #24 (line in Coconut source)
from prelude.Test.StateMachine.BoxDrawer import exec_  #24 (line in Coconut source)
from prelude.Test.StateMachine.BoxDrawer import Open  #24 (line in Coconut source)
from prelude.Test.StateMachine.Logic import And  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import Annotate  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import AnnotateC  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import boolean  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import Bot  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import BotC  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import Counterexample  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import EitherC  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import exists  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import ExistsC  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import Fst  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import Logic  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import logic  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import Snd  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import Top  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import VFalse  #25 (line in Coconut source)
from prelude.Test.StateMachine.Logic import VTrue  #25 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import CheckEverything  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import CheckNothing  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import commandNames  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import coversAll  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import executeCommands  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import ExecutionState  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import generateCommands  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import getLog  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import initValidateEnv  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import shrinkAndValidate  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import putLazily  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import startingState  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import ValidateEnv  #44 (line in Coconut source)
from prelude.Test.StateMachine.Sequential import withCleanup  #44 (line in Coconut source)
from prelude.Test.StateMachine.Types import Command  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import Commands  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import completeHistory  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import Exception  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import getUsedVars  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import History  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import HistoryEvent  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import interleavings  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import Invocation  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import mkModel  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import newCounter  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import Ok  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import ParallelCommands  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import Pid  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import Reason  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import Response  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import runGenSym  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types import StateMachine  #60 (line in Coconut source)
from prelude.Test.StateMachine.Utils import DontShrink  #65 (line in Coconut source)
from prelude.Test.StateMachine.Utils import inSequence  #65 (line in Coconut source)
from prelude.Test.StateMachine.Utils import MustShrink  #65 (line in Coconut source)
from prelude.Test.StateMachine.Utils import pickOneReturnRestL  #65 (line in Coconut source)
from prelude.Test.StateMachine.Utils import ShouldShrink  #65 (line in Coconut source)
from prelude.Test.StateMachine.Utils import whenFailM  #65 (line in Coconut source)
from prelude.Test.StateMachine.Utils import withoutSome  #65 (line in Coconut source)
from prelude.Text.Show.Pretty import ppShow  #74 (line in Coconut source)

if TYPE_CHECKING:  #76 (line in Coconut source)
    _Machine = _coconut.TypeAliasType("_Machine", 'StateMachine[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    _Machine = _coconut_type_alias('_Machine', 'StateMachine[T.Any, T.Any, T.Any]', _coconut.globals())  #76 (line in Coconut source)

if TYPE_CHECKING:  #77 (line in Coconut source)
    _Commands = _coconut.TypeAliasType("_Commands", 'Commands[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    _Commands = _coconut_type_alias('_Commands', 'Commands[T.Any, T.Any]', _coconut.globals())  #77 (line in Coconut source)

if TYPE_CHECKING:  #78 (line in Coconut source)
    _Parallel = _coconut.TypeAliasType("_Parallel", 'ParallelCommands[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    _Parallel = _coconut_type_alias('_Parallel', 'ParallelCommands[T.Any, T.Any]', _coconut.globals())  #78 (line in Coconut source)

if TYPE_CHECKING:  #79 (line in Coconut source)
    _Ran = _coconut.TypeAliasType("_Ran", '(_coconut.typing.Tuple[History[T.Any, T.Any], T.Any, Logic])')  # type: _coconut.typing.TypeAlias  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    _Ran = _coconut_type_alias('_Ran', '(_coconut.typing.Tuple[History[T.Any, T.Any], T.Any, Logic])', _coconut.globals())  #79 (line in Coconut source)



# Making commands:


@_coconut_tco  #85 (line in Coconut source)
def forAllParallelCommands(  #85 (line in Coconut source)
    sm: _Machine,  #86 (line in Coconut source)
    minSize: Maybe[int],  #87 (line in Coconut source)
    prop: _coconut.typing.Callable[[_Parallel], T.Any]  #88 (line in Coconut source)
    ) -> Property:  #89 (line in Coconut source)
    """
    forAllParallelCommands ::
        Testable prop =>
            StateMachine model cmd m resp -> Maybe Int -> (ParallelCommands cmd resp -> prop) -> Property
    -- for commands in two threads, each tried 10 times, since a race doesn't always happen
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(forAllParallelCommandsNTimes)(sm, minSize, 10, prop)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllParallelCommands)  #85 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def forAllParallelCommandsNTimes(  #99 (line in Coconut source)
    sm: _Machine,  #100 (line in Coconut source)
    minSize: Maybe[int],  #101 (line in Coconut source)
    times: int,  #102 (line in Coconut source)
    prop: _coconut.typing.Callable[[_Parallel], T.Any]  #103 (line in Coconut source)
    ) -> Property:  #104 (line in Coconut source)
    """
    forAllParallelCommandsNTimes ::
        Testable prop =>
            StateMachine model cmd m resp -> Maybe Int -> Int -> (ParallelCommands cmd resp -> prop)
                -> Property
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(_for_all)(sm, generateParallelCommands(sm, minSize), times, prop)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllParallelCommandsNTimes)  #99 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def forAllNParallelCommands(  #114 (line in Coconut source)
    sm: _Machine,  #115 (line in Coconut source)
    threads: int,  #116 (line in Coconut source)
    prop: _coconut.typing.Callable[[_Parallel], T.Any]  #117 (line in Coconut source)
    ) -> Property:  #118 (line in Coconut source)
    """
    forAllNParallelCommands ::
        Testable prop =>
            StateMachine model cmd m resp -> Int -> (NParallelCommands cmd resp -> prop) -> Property
    -- for commands in a number of threads
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(forAllNParallelCommandsNTimes)(sm, threads, 10, prop)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllNParallelCommands)  #114 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def forAllNParallelCommandsNTimes(  #128 (line in Coconut source)
    sm: _Machine,  #129 (line in Coconut source)
    threads: int,  #130 (line in Coconut source)
    times: int,  #131 (line in Coconut source)
    prop: _coconut.typing.Callable[[_Parallel], T.Any]  #132 (line in Coconut source)
    ) -> Property:  #133 (line in Coconut source)
    """
    forAllNParallelCommandsNTimes ::
        Testable prop =>
            StateMachine model cmd m resp -> Int -> Int -> (NParallelCommands cmd resp -> prop)
                -> Property
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(_for_all)(sm, generateNParallelCommands(sm, threads), times, prop)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllNParallelCommandsNTimes)  #128 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _for_all(  #143 (line in Coconut source)
    sm: _Machine,  #144 (line in Coconut source)
    gen: Gen[_Parallel],  #145 (line in Coconut source)
    times: int,  #146 (line in Coconut source)
    prop: _coconut.typing.Callable[[_Parallel], T.Any]  #147 (line in Coconut source)
    ) -> Property:  #148 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(  #149 (line in Coconut source)
        gen, _coconut_partial(shrinkParallelCommands, sm), ppShow, lambda cmds: conjoin([prop(cmds),] * times))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all)  #143 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def generateParallelCommands(  #154 (line in Coconut source)
    sm: _Machine,  #155 (line in Coconut source)
    minSize: Maybe[int]=nothing  #156 (line in Coconut source)
    ) -> Gen[_Parallel]:  #157 (line in Coconut source)
    """
    generateParallelCommands ::
        StateMachine model cmd m resp -> Maybe Int -> Gen (ParallelCommands cmd resp)
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_generated)(sm, 2, minSize)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateParallelCommands)  #154 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def generateNParallelCommands(sm: _Machine, threads: int) -> Gen[_Parallel]:  #165 (line in Coconut source)
    """
    generateNParallelCommands ::
        StateMachine model cmd m resp -> Int -> Gen (NParallelCommands cmd resp)
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_generated)(sm, threads, nothing)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateNParallelCommands)  #165 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _generated(sm: _Machine, threads: int, minSize: Maybe[int]) -> Gen[_Parallel]:  #173 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda size, rng: _split(  #174 (line in Coconut source)
        sm,  #175 (line in Coconut source)
        threads,  #176 (line in Coconut source)
        list(generateCommands(sm, minSize).run(size, rng).unCommands),  #177 (line in Coconut source)
        rng.randint(0, size // 3)))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generated)  #173 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _split(  #182 (line in Coconut source)
    sm: _Machine,  #183 (line in Coconut source)
    threads: int,  #184 (line in Coconut source)
    cmds: T.List[Command[T.Any, T.Any]],  #185 (line in Coconut source)
    before: int  #186 (line in Coconut source)
    ) -> _Parallel:  #187 (line in Coconut source)
    """Commands to do first, and then as many at once as can be done in any order."""  #188 (line in Coconut source)
    _coconut_where_first_0 = Commands(cmds[:before])  #193 (line in Coconut source)


    return _coconut_tail_call_of(ParallelCommands)(  #189 (line in Coconut source)
        _coconut_where_first_0,  #190 (line in Coconut source)
        _suffixes(sm, threads, advanceModel(sm, sm.initModel, _coconut_where_first_0), cmds[before:], []))  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #182 (line in Coconut source)


if TYPE_CHECKING:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def _suffixes(sm: _Machine, threads: int, model: T.Any, cmds: T.List[Command[T.Any, T.Any]], done: T.List[T.List[_Commands]]) -> T.List[T.List[_Commands]]:  #196 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((cmds,)))  #204 (line in Coconut source)
        if _coconut.isinstance(cmds, _coconut.abc.Sequence) and _coconut.len(cmds) == 0:  #204 (line in Coconut source)
            return done  #204 (line in Coconut source)
        safe = _count_safe(sm, model, cmds)  #206 (line in Coconut source)
        return _suffixes(  #207 (line in Coconut source)
            sm,  #208 (line in Coconut source)
            threads,  #209 (line in Coconut source)
            advanceModel(sm, model, Commands(cmds[:safe])),  #210 (line in Coconut source)
            cmds[safe:],  #211 (line in Coconut source)
            done + [_shared(threads, cmds[:safe]),])  #212 (line in Coconut source)


else:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    @_coconut_match_params('0 sm, threads, model, cmds, done', {"sm": '_Machine', "threads": 'int', "model": 'T.Any', "cmds": 'T.List[Command[T.Any, T.Any]]', "done": 'T.List[T.List[_Commands]]', "return": 'T.List[T.List[_Commands]]'})  #196 (line in Coconut source)
    def _suffixes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)

        while True:  #196 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #196 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #196 (line in Coconut source)
            if not _coconut_match_check_0:  #204 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 4) != ("done" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3]  #204 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("done")  #204 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #204 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_1  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_0 = True  #204 (line in Coconut source)
                if _coconut_match_check_0:  #204 (line in Coconut source)
                    done = _coconut_match_set_name_done  #204 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #204 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, _, [], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #204 (line in Coconut source)

                    return done  #204 (line in Coconut source)

            if not _coconut_match_check_0:  #205 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #205 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("sm" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("threads" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("model" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("cmds" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("done" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("sm")  #205 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("threads")  #205 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("model")  #205 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("cmds")  #205 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("done")  #205 (line in Coconut source)
                    _coconut_match_set_name_sm = _coconut_match_temp_2  #205 (line in Coconut source)
                    _coconut_match_set_name_threads = _coconut_match_temp_3  #205 (line in Coconut source)
                    _coconut_match_set_name_model = _coconut_match_temp_4  #205 (line in Coconut source)
                    _coconut_match_set_name_cmds = _coconut_match_temp_5  #205 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_6  #205 (line in Coconut source)
                    if not _coconut_match_kwargs:  #205 (line in Coconut source)
                        _coconut_match_check_0 = True  #205 (line in Coconut source)
                if _coconut_match_check_0:  #205 (line in Coconut source)
                    sm = _coconut_match_set_name_sm  #205 (line in Coconut source)
                    threads = _coconut_match_set_name_threads  #205 (line in Coconut source)
                    model = _coconut_match_set_name_model  #205 (line in Coconut source)
                    cmds = _coconut_match_set_name_cmds  #205 (line in Coconut source)
                    done = _coconut_match_set_name_done  #205 (line in Coconut source)

                    safe = _count_safe(sm, model, cmds)  #206 (line in Coconut source)
                    try:  #207 (line in Coconut source)
                        _coconut_tre_check_0 = _suffixes is _coconut_recursive_func_0  #207 (line in Coconut source)
                    except _coconut.NameError:  #207 (line in Coconut source)
                        _coconut_tre_check_0 = False  #207 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #207 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (sm, threads,  #207 (line in Coconut source)
                            advanceModel(sm, model, Commands(cmds[:safe])),  #210 (line in Coconut source)
                            cmds[safe:],  #211 (line in Coconut source)
                            done + [_shared(threads, cmds[:safe]),],), {}  #212 (line in Coconut source)
                        continue  #207 (line in Coconut source)
                    else:  #207 (line in Coconut source)
                        return _coconut_tail_call_of(_suffixes)(  #207 (line in Coconut source)
                            sm,  #208 (line in Coconut source)
                            threads,  #209 (line in Coconut source)
                            advanceModel(sm, model, Commands(cmds[:safe])),  #210 (line in Coconut source)
                            cmds[safe:],  #211 (line in Coconut source)
                            done + [_shared(threads, cmds[:safe]),])  #212 (line in Coconut source)




            if _coconut_match_check_0 is False:  #196 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _suffixes', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)
            return None  #196 (line in Coconut source)

    _coconut_recursive_func_0 = _suffixes  #196 (line in Coconut source)



def _shared(threads: int, cmds: T.List[Command[T.Any, T.Any]]) -> T.List[_Commands]:  #216 (line in Coconut source)
    """The same number of commands for each thread, with those that are left over for the last."""  #217 (line in Coconut source)
    _coconut_where_each_0 = len(cmds) // threads  #224 (line in Coconut source)


    # (Haskell also takes at most this many, since there are so many orders)
    return [  #218 (line in Coconut source)
        Commands(  #219 (line in Coconut source)
            cmds[i * _coconut_where_each_0:] if i == threads - 1 else cmds[i * _coconut_where_each_0:(i + 1) * _coconut_where_each_0])  #220 (line in Coconut source)
        for i in range(threads)]  #222 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shared)  #216 (line in Coconut source)


_MOST_AT_ONCE = 6  #228 (line in Coconut source)


def _count_safe(sm: _Machine, model: T.Any, cmds: T.List[Command[T.Any, T.Any]]) -> int:  #231 (line in Coconut source)
    """How many of the first commands can be done in any order (or 1, if the first can't be done)."""  #232 (line in Coconut source)
    return (reduce)(lambda _, n: n, (takewhile)(  #233 (line in Coconut source)
        lambda n: parallelSafe(sm, model, Commands(cmds[:n])),  #234 (line in Coconut source)
        range(1, min(len(cmds), _MOST_AT_ONCE) + 1))  #233 (line in Coconut source)
        , 1)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count_safe)  #231 (line in Coconut source)


def parallelSafe(sm: _Machine, model: T.Any, cmds: _Commands) -> bool:  #238 (line in Coconut source)
    """
    parallelSafe :: StateMachine model cmd m resp -> model Symbolic -> Commands cmd resp -> Bool
    -- whether every order of the commands is possible
    """  #242 (line in Coconut source)
    # (orders that have the same commands left and lead to equal models go on as one)
    return reduce(  #244 (line in Coconut source)
        lambda states, _: states if states is None else _after_one_more(sm, states),  #245 (line in Coconut source)
        cmds.unCommands,  #246 (line in Coconut source)
        [(tuple(cmds.unCommands), model),]  #247 (line in Coconut source)
        ) is not None  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallelSafe)  #238 (line in Coconut source)


def _after_one_more(  #251 (line in Coconut source)
    sm: _Machine,  #252 (line in Coconut source)
    states: T.List[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], T.Any])]) -> _coconut.typing.Optional[T.List[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], T.Any])]]:  #253 (line in Coconut source)
    """Where one more command leads, or None if there's one that isn't possible."""  #255 (line in Coconut source)
    return reduce(_with_state, (  #256 (line in Coconut source)
        (left[:i] + left[i + 1:], sm.transition(model, c.command, c.response))  #257 (line in Coconut source)
        for left, model in states  #258 (line in Coconut source)
        for i, c in enumerate(left))  #259 (line in Coconut source)
        , []) if all((_possible(sm, model, c) for left, model in states for c in left)) else None  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_one_more)  #251 (line in Coconut source)


def _with_state(states: T.List[T.Any], state: T.Any) -> T.List[T.Any]:  #263 (line in Coconut source)
    return states if state in states else states + [state,]  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_state)  #263 (line in Coconut source)


def _possible(sm: _Machine, model: T.Any, c: Command[T.Any, T.Any]) -> bool:  #267 (line in Coconut source)
    return boolean(sm.precondition(model, c.command)) and (  #268 (line in Coconut source)
        len(c.vars_)  #269 (line in Coconut source)
        == len(getUsedVars(runGenSym(sm.mock(model, c.command), newCounter)[0])))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_possible)  #267 (line in Coconut source)


def advanceModel(sm: _Machine, model: T.Any, cmds: _Commands) -> T.Any:  #274 (line in Coconut source)
    """
    advanceModel :: StateMachine model cmd m resp -> model Symbolic -> Commands cmd resp -> model Symbolic
    """  #277 (line in Coconut source)
    return reduce(  #278 (line in Coconut source)
        lambda so_far, c: sm.transition(so_far, c.command, c.response),  #279 (line in Coconut source)
        cmds.unCommands,  #280 (line in Coconut source)
        model)  #281 (line in Coconut source)


# Shrinking them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(advanceModel)  #274 (line in Coconut source)


def shrinkParallelCommands(sm: _Machine, cmds: _Parallel) -> _coconut.typing.Iterable[_Parallel]:  #288 (line in Coconut source)
    """
    shrinkParallelCommands ::
        StateMachine model cmd m resp -> ParallelCommands cmd resp -> [ParallelCommands cmd resp]
    -- with fewer commands, with one that's smaller, or with one done before the threads start
    """  #293 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: flatten((shrinkAndValidateParallel(sm, DontShrink(), fewer) for fewer in _with_fewer(cmds))), lambda: (  #294 (line in Coconut source)
        shrinkAndValidateParallel(sm, MustShrink(), cmds)),  #295 (line in Coconut source)
        lambda: _with_one_before(cmds))))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkParallelCommands)  #288 (line in Coconut source)


def _with_fewer(cmds: _Parallel) -> _coconut.typing.Iterable[_Parallel]:  #299 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #300 (line in Coconut source)
        (lambda: (  #299 (line in Coconut source)
        cmds._replace(prefix=Commands(some))  #300 (line in Coconut source)
        for some in withoutSome(list(cmds.prefix.unCommands))),  #301 (line in Coconut source)
        lambda: (  #302 (line in Coconut source)
        cmds._replace(suffixes=some) for some in withoutSome(list(cmds.suffixes))),  #303 (line in Coconut source)
        lambda: (  #304 (line in Coconut source)
        cmds._replace(  #305 (line in Coconut source)
            suffixes=_replaced(cmds.suffixes, i, _replaced(suffix, j, Commands(some))))  #306 (line in Coconut source)
        for i, suffix in enumerate(cmds.suffixes)  #308 (line in Coconut source)
        for j, thread in enumerate(suffix)  #309 (line in Coconut source)
        for some in withoutSome(list(thread.unCommands))))))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_fewer)  #299 (line in Coconut source)


def _replaced(  #314 (line in Coconut source)
    xs: _coconut.typing.Sequence[T.Any],  #315 (line in Coconut source)
    i: int,  #316 (line in Coconut source)
    x: T.Any  #317 (line in Coconut source)
    ) -> T.List[T.Any]:  #318 (line in Coconut source)
    return [*xs[:i], x, *xs[i + 1:]]  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #314 (line in Coconut source)


if TYPE_CHECKING:  #321 (line in Coconut source)
    def _with_one_before(cmds: _Parallel) -> T.List[_Parallel]:  #321 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ParallelCommands, 'ParallelCommands', 2)  # type: _coconut_matched_fields  #323 (line in Coconut source)
        if _coconut.isinstance(cmds, ParallelCommands) and _coconut.bool():  #323 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(ParallelCommands)(cmds))[1]  #323 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #323 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #323 (line in Coconut source)
            prefix = _coconut.data_fields_tuple(_coconut.fields_of(ParallelCommands)(cmds))[0]  #323 (line in Coconut source)
            suffix = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #323 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_0)[1:]  #324 (line in Coconut source)
            return [ParallelCommands(  #324 (line in Coconut source)
                    Commands([*prefix.unCommands, first]), [list(map(Commands, left)), *rest])  #325 (line in Coconut source)
                for first, left in pickOneReturnRestL(  #327 (line in Coconut source)
                    [list(thread.unCommands) for thread in suffix])]  #328 (line in Coconut source)
        return []  #331 (line in Coconut source)


else:  #321 (line in Coconut source)
    @_coconut_match_params('1 cmds', {"cmds": '_Parallel', "return": 'T.List[_Parallel]'})  #321 (line in Coconut source)
    def _with_one_before(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #321 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #321 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #321 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #321 (line in Coconut source)
        if not _coconut_match_check_1:  #323 (line in Coconut source)
            if _coconut_match_args_len == 1:  #323 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ParallelCommands if TYPE_CHECKING or _coconut_type(ParallelCommands) is _coconut_type else _coconut_checkable(ParallelCommands)):  #323 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, ParallelCommands, 'ParallelCommands', 2)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #323 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_8[0]  #323 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[1]  #323 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) >= 1):  #323 (line in Coconut source)
                            _coconut_match_set_name_suffix = _coconut_match_temp_9[0]  #323 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut.list(_coconut_match_temp_9)[1:]  #323 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_10  #323 (line in Coconut source)
                            if not _coconut_match_kwargs:  #323 (line in Coconut source)
                                _coconut_match_check_1 = True  #323 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #323 (line in Coconut source)
                        _coconut_match_check_1 = None  #323 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, ParallelCommands, 'ParallelCommands', 2, ())  #323 (line in Coconut source)
            if _coconut_match_check_1:  #323 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #323 (line in Coconut source)
                suffix = _coconut_match_set_name_suffix  #323 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #323 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #323 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ParallelCommands(prefix, [suffix] + rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #323 (line in Coconut source)

                return [ParallelCommands(  #324 (line in Coconut source)
                        Commands([*prefix.unCommands, first]), [list(map(Commands, left)), *rest])  #325 (line in Coconut source)
                    for first, left in pickOneReturnRestL(  #327 (line in Coconut source)
                        [list(thread.unCommands) for thread in suffix])]  #328 (line in Coconut source)

        if not _coconut_match_check_1:  #331 (line in Coconut source)
            if _coconut_match_args_len == 1:  #331 (line in Coconut source)
                if not _coconut_match_kwargs:  #331 (line in Coconut source)
                    _coconut_match_check_1 = True  #331 (line in Coconut source)
            if _coconut_match_check_1:  #331 (line in Coconut source)

                return []  #331 (line in Coconut source)



        if not _coconut_match_check_1:  #321 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_one_before', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #321 (line in Coconut source)




def shrinkAndValidateParallel(  #334 (line in Coconut source)
    sm: _Machine,  #335 (line in Coconut source)
    how: ShouldShrink,  #336 (line in Coconut source)
    cmds: _Parallel) -> _coconut.typing.Iterable[_Parallel]:  #337 (line in Coconut source)
    """
    shrinkAndValidateParallel ::
        StateMachine model cmd m resp -> ShouldShrink -> ParallelCommands cmd resp
            -> [ParallelCommands cmd resp]
    """  #343 (line in Coconut source)
    # the commands that are done before are like threads after which nothing goes on: only one
    return (  #345 (line in Coconut source)
        ParallelCommands(prefix, suffixes)  #346 (line in Coconut source)
        for _, ([prefix], *suffixes) in inSequence(  #347 (line in Coconut source)
            _coconut_partial(_validated_threads, sm),  #348 (line in Coconut source)
            how,  #349 (line in Coconut source)
            initValidateEnv(sm.initModel),  #350 (line in Coconut source)
            [[cmds.prefix,], *map(list, cmds.suffixes)]))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkAndValidateParallel)  #334 (line in Coconut source)


def _validated_threads(  #356 (line in Coconut source)
    sm: _Machine,  #357 (line in Coconut source)
    how: ShouldShrink,  #358 (line in Coconut source)
    env: ValidateEnv[T.Any],  #359 (line in Coconut source)
    threads: T.List[_Commands]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[ValidateEnv[T.Any], T.List[_Commands]])]:  #360 (line in Coconut source)
    """Threads that all start from the same environment, each with new names for what it makes."""  #362 (line in Coconut source)
    return (  #363 (line in Coconut source)
        (after, found)  #364 (line in Coconut source)
        for after, found in inSequence(_coconut_partial(_validated_thread, sm, env), how, None, threads))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_validated_threads)  #356 (line in Coconut source)


def _validated_thread(  #369 (line in Coconut source)
    sm: _Machine,  #370 (line in Coconut source)
    start: ValidateEnv[T.Any],  #371 (line in Coconut source)
    how: ShouldShrink,  #372 (line in Coconut source)
    before: _coconut.typing.Optional[ValidateEnv[T.Any]],  #373 (line in Coconut source)
    cmds: _Commands) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[ValidateEnv[T.Any], _Commands])]:  #374 (line in Coconut source)
    return (  #376 (line in Coconut source)
        (after if before is None else _combined(sm, before, after, found), found)  #377 (line in Coconut source)
        for after, found in shrinkAndValidate(  #378 (line in Coconut source)
            sm,  #379 (line in Coconut source)
            how,  #380 (line in Coconut source)
            start if before is None else start._replace(veCounter=before.veCounter),  #381 (line in Coconut source)
            cmds))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_validated_thread)  #369 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def _combined(  #387 (line in Coconut source)
    sm: _Machine,  #388 (line in Coconut source)
    left: ValidateEnv[T.Any],  #389 (line in Coconut source)
    right: ValidateEnv[T.Any],  #390 (line in Coconut source)
    cmds: _Commands  #391 (line in Coconut source)
    ) -> ValidateEnv[T.Any]:  #392 (line in Coconut source)
    """The environment after two threads, of which the second did some commands."""  #393 (line in Coconut source)
    return _coconut_tail_call_of(ValidateEnv)(  #394 (line in Coconut source)
        advanceModel(sm, left.veModel, cmds),  #395 (line in Coconut source)
        frozendict({**right.veScope, **left.veScope}),  #396 (line in Coconut source)
        right.veCounter)  #397 (line in Coconut source)


# Running them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #387 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def runParallelCommands(sm: _Machine, cmds: _Parallel) -> PropertyM[_Ran]:  #404 (line in Coconut source)
    """
    runParallelCommands ::
        StateMachine model cmd m resp -> ParallelCommands cmd resp
            -> PropertyM m (History cmd resp, model Concrete, Logic)
    -- what happened, the model at the end, and that it could have happened with one command at a time
    """  #410 (line in Coconut source)
    if TYPE_CHECKING:  #411 (line in Coconut source)
        _coconut_lambda_0 = (  #412 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #411 (line in Coconut source)
            hist, model, And(_expected(reason), linearise(sm, hist)))) for  #412 (line in Coconut source)
            [hist, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [model, reason] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #411 (line in Coconut source)
    else:  #411 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #411 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #411 (line in Coconut source)
            if TYPE_CHECKING:  #411 (line in Coconut source)
                _coconut_match_set_name_hist = _coconut.unmatched  #411 (line in Coconut source)
                _coconut_match_set_name_model = _coconut.unmatched  #411 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut.unmatched  #411 (line in Coconut source)
                hist = _coconut.unmatched  #411 (line in Coconut source)
                model = _coconut.unmatched  #411 (line in Coconut source)
                reason = _coconut.unmatched  #411 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #411 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #411 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #411 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((hist, (model, reason)))', _coconut_match_args, _coconut_match_kwargs)  #411 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_args[0]  #411 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #411 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((hist, (model, reason)))', _coconut_match_args, _coconut_match_kwargs)  #411 (line in Coconut source)
            _coconut_match_set_name_hist = _coconut_match_temp_11[0]  #411 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_temp_11[1]  #411 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #411 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((hist, (model, reason)))', _coconut_match_args, _coconut_match_kwargs)  #411 (line in Coconut source)
            _coconut_match_set_name_model = _coconut_match_temp_12[0]  #411 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_match_temp_12[1]  #411 (line in Coconut source)
            if _coconut_match_kwargs:  #411 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((hist, (model, reason)))', _coconut_match_args, _coconut_match_kwargs)  #411 (line in Coconut source)
            hist = _coconut_match_set_name_hist  #411 (line in Coconut source)
            model = _coconut_match_set_name_model  #411 (line in Coconut source)
            reason = _coconut_match_set_name_reason  #411 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #411 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((hist, (model, reason)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #411 (line in Coconut source)
            return (hist, model, And(_expected(reason), linearise(sm, hist)))  #412 (line in Coconut source)

    return _coconut_tail_call_of(run)(_ran(sm, cmds).__fmap__(((lambda _coconut_lambda_arg_0: ([((  #411 (line in Coconut source)
        hist, model, And(_expected(reason), linearise(sm, hist)))) for  #412 (line in Coconut source)
        [hist, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [model, reason] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParallelCommands)  #404 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def runParallelCommands_(  #416 (line in Coconut source)
    sm: _Machine,  #417 (line in Coconut source)
    complete: _coconut.typing.Callable[[T.Any], T.Any],  #418 (line in Coconut source)
    cmds: _Parallel  #419 (line in Coconut source)
    ) -> PropertyM[_Ran]:  #420 (line in Coconut source)
    """
    runParallelCommands' ::
        StateMachine model cmd m resp -> (cmd Concrete -> resp Concrete) -> ParallelCommands cmd resp
            -> PropertyM m (History cmd resp, model Concrete, Logic)
    -- for semantics that can raise exceptions: complete gives a response for commands that did
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of(run)(_ran(sm, cmds).__fmap__(_coconut_partial(_completed, sm, complete)))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParallelCommands_)  #416 (line in Coconut source)


def _completed(sm: _Machine, complete: _coconut.typing.Callable[[T.Any], T.Any], ran: T.Any) -> _Ran:  #430 (line in Coconut source)
    _coconut_where_hist_0, (_coconut_where_model_0, _coconut_where___0) = ran  #432 (line in Coconut source)
    _coconut_where_completed_0 = completeHistory(complete, _coconut_where_hist_0)  #433 (line in Coconut source)


    return (_coconut_where_completed_0, _coconut_where_model_0, linearise(sm, _coconut_where_completed_0))  #431 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_completed)  #430 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def _ran(  #436 (line in Coconut source)
    sm: _Machine,  #437 (line in Coconut source)
    cmds: _Parallel  #438 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[History[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, Reason])])]:  #439 (line in Coconut source)
    return _coconut_tail_call_of(withCleanup)(sm, _coconut_partial(_executed, sm, cmds))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ran)  #436 (line in Coconut source)


@do  #443 (line in Coconut source)
@_coconut_lazy_annotated  #444 (line in Coconut source)
async def _executed(sm: _Machine, cmds: _Parallel, log: T.Any) -> IO[(_coconut.typing.Tuple[T.Any, Reason])]:  #444 (line in Coconut source)
    reason, state = await executeCommands(  #445 (line in Coconut source)
        sm, log, Pid(0), CheckEverything(), cmds.prefix, startingState(sm))  #446 (line in Coconut source)
    problem = await (  #448 (line in Coconut source)
        _executed_suffixes(sm, log, [list(suffix) for suffix in cmds.suffixes], state)  #449 (line in Coconut source)
        if reason == Ok()  #450 (line in Coconut source)
        else pure(reason))  #451 (line in Coconut source)
    hist = await getLog(log)  #453 (line in Coconut source)
    return pure((mkModel(sm, hist), problem))  #454 (line in Coconut source)



@do  #457 (line in Coconut source)
@_coconut_lazy_annotated  #458 (line in Coconut source)
async def _executed_suffixes(  #458 (line in Coconut source)
    sm: _Machine,  #459 (line in Coconut source)
    log: T.Any,  #460 (line in Coconut source)
    suffixes: T.List[T.List[_Commands]],  #461 (line in Coconut source)
    state: ExecutionState  #462 (line in Coconut source)
    ) -> IO[Reason]:  #463 (line in Coconut source)
    """The first problem of any thread, after which the next suffixes aren't started."""  #464 (line in Coconut source)
    if not suffixes:  #465 (line in Coconut source)
        return pure(Ok())  #466 (line in Coconut source)
    first, *rest = suffixes  #467 (line in Coconut source)
    if TYPE_CHECKING:  #468 (line in Coconut source)
        _coconut_lambda_1 = (  #469 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #468 (line in Coconut source)
            executeCommands(sm, log, Pid(i), CheckNothing(), thread, state))) for  #469 (line in Coconut source)
            [i, thread] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #468 (line in Coconut source)
    else:  #468 (line in Coconut source)
        @_coconut_tco  #468 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #468 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)
            if TYPE_CHECKING:  #468 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #468 (line in Coconut source)
                _coconut_match_set_name_thread = _coconut.unmatched  #468 (line in Coconut source)
                i = _coconut.unmatched  #468 (line in Coconut source)
                thread = _coconut.unmatched  #468 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #469 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #468 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, thread))', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #468 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #468 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, thread))', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_13[0]  #468 (line in Coconut source)
            _coconut_match_set_name_thread = _coconut_match_temp_13[1]  #468 (line in Coconut source)
            if _coconut_match_kwargs:  #468 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, thread))', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
            i = _coconut_match_set_name_i  #468 (line in Coconut source)
            thread = _coconut_match_set_name_thread  #468 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #468 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, thread))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #468 (line in Coconut source)
            return _coconut_tail_call_of(executeCommands)(sm, log, Pid(i), CheckNothing(), thread, state)  #469 (line in Coconut source)

    found = await forConcurrently(list(enumerate(first, 1)), (((lambda _coconut_lambda_arg_0: ([((  #468 (line in Coconut source)
        executeCommands(sm, log, Pid(i), CheckNothing(), thread, state))) for  #469 (line in Coconut source)
        [i, thread] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #468 (line in Coconut source)
    problem = next((reason for reason, _ in found if reason != Ok()), Ok())  #471 (line in Coconut source)
    env = frozendict({  #472 (line in Coconut source)
        var: x for _, after in found for var, x in after.environment.items()})  #473 (line in Coconut source)
    return pure(problem) if problem != Ok() else (  #475 (line in Coconut source)
        _executed_suffixes(sm, log, rest, state._replace(environment=env)))  #476 (line in Coconut source)



@_coconut_tco  #480 (line in Coconut source)
def _expected(reason: Reason) -> Logic:  #480 (line in Coconut source)
    if reason == Ok():  #481 (line in Coconut source)
        return _coconut_tail_call_of(Top)()  #481 (line in Coconut source)
    return _coconut_tail_call_of(Annotate)(show(reason), Bot())  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #480 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def linearise(sm: _Machine, hist: History[T.Any, T.Any]) -> Logic:  #485 (line in Coconut source)
    """
    linearise :: StateMachine model cmd m resp -> History cmd resp -> Logic
    -- that there's an order in which the commands could have been done, one at a time
    """  #489 (line in Coconut source)
    if hist.unHistory:  #492 (line in Coconut source)
        return _coconut_tail_call_of(_some_order)(sm, sm.initModel, list(interleavings(hist.unHistory)))  #491 (line in Coconut source)
    return _coconut_tail_call_of(Top)()  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearise)  #485 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def _some_order(sm: _Machine, model: T.Any, orders: _coconut.typing.Sequence[Node[T.Any]]) -> Logic:  #497 (line in Coconut source)
    return _coconut_tail_call_of(exists)(orders, lambda node: And(  #498 (line in Coconut source)
        sm.postcondition(model, node.rootLabel.command, node.rootLabel.response),  #499 (line in Coconut source)
        _later_orders(  #500 (line in Coconut source)
            sm,  #501 (line in Coconut source)
            sm.transition(model, node.rootLabel.command, node.rootLabel.response),  #502 (line in Coconut source)
            list(node.subForest))))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some_order)  #497 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def _later_orders(sm: _Machine, model: T.Any, orders: _coconut.typing.Sequence[Node[T.Any]]) -> Logic:  #508 (line in Coconut source)
    if orders:  #509 (line in Coconut source)
        return _coconut_tail_call_of(_some_order)(sm, model, orders)  #509 (line in Coconut source)
    return _coconut_tail_call_of(Top)()  #509 (line in Coconut source)


# Showing what happened:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later_orders)  #508 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def prettyParallelCommands(cmds: _Parallel, ran: _Ran) -> PropertyM[Unit]:  #515 (line in Coconut source)
    """
    prettyParallelCommands ::
        MonadIO m =>
            ParallelCommands cmd resp -> (History cmd resp, model Concrete, Logic) -> PropertyM m ()
    -- checks what runParallelCommands gives, with a picture for when it isn't right
    """  #521 (line in Coconut source)
    _coconut_where_hist_1, _coconut_where___1, _coconut_where_l_0 = ran  #523 (line in Coconut source)
    _coconut_where_value_0 = logic(_coconut_where_l_0)  #524 (line in Coconut source)


    return _coconut_tail_call_of((whenFailM))(putLazily(lambda: _problem(cmds, _coconut_where_hist_1, _coconut_where_value_0)), (_coconut_where_value_0 == VTrue()))  #522 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyParallelCommands)  #515 (line in Coconut source)


if TYPE_CHECKING:  #527 (line in Coconut source)
    def _problem(cmds: _Parallel, hist: History[T.Any, T.Any], value: T.Any) -> str:  #527 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #527 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(VFalse, 1)[0] or VFalse) or _coconut.isinstance(value, _coconut.unhandled_data_type(VTrue, 0)[0] or VTrue):  #527 (line in Coconut source)
                pass  #527 (line in Coconut source)
            else:  #527 (line in Coconut source)
                _coconut.match_must_be_total(value)  #527 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, VFalse, 'VFalse', 1)  # type: _coconut_matched_fields  #529 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, VTrue, 'VTrue', 0)  # type: _coconut_matched_fields  #532 (line in Coconut source)
        if _coconut.isinstance(value, VFalse):  #529 (line in Coconut source)
            ce = _coconut.data_fields_tuple(_coconut.fields_of(VFalse)(value))[0]  #529 (line in Coconut source)
            return (f"\n{toBoxDrawings(cmds, hist)}\n{show(simplify(ce))}\n")  #530 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(VTrue, _coconut.typing.cast(VTrue, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #532 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_0):  #532 (line in Coconut source)
            return ""  #532 (line in Coconut source)


        raise _coconut.NotImplementedError  #527 (line in Coconut source)
else:  #527 (line in Coconut source)
    @_coconut_match_params('3 cmds, hist, value', {"cmds": '_Parallel', "hist": 'History[T.Any, T.Any]', "value": 'T.Any', "return": 'str'})  #527 (line in Coconut source)
    def _problem(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #527 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #527 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #527 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #527 (line in Coconut source)
        if not _coconut_match_check_2:  #529 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cmds" not in _coconut_match_kwargs) and ("hist" not in _coconut_match_kwargs):  #529 (line in Coconut source)
                _coconut_match_set_name_cmds = _coconut_match_args[0]  #529 (line in Coconut source)
                _coconut_match_set_name_hist = _coconut_match_args[1]  #529 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #529 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, VFalse if TYPE_CHECKING or _coconut_type(VFalse) is _coconut_type else _coconut_checkable(VFalse)):  #529 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, VFalse, 'VFalse', 1)  # type: _coconut_matched_fields  #529 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #529 (line in Coconut source)
                        _coconut_match_set_name_ce = _coconut_match_temp_15[0]  #529 (line in Coconut source)
                        if not _coconut_match_kwargs:  #529 (line in Coconut source)
                            _coconut_match_check_2 = True  #529 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #529 (line in Coconut source)
                        _coconut_match_check_2 = None  #529 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, VFalse, 'VFalse', 1, ())  #529 (line in Coconut source)
            if _coconut_match_check_2:  #529 (line in Coconut source)
                cmds = _coconut_match_set_name_cmds  #529 (line in Coconut source)
                hist = _coconut_match_set_name_hist  #529 (line in Coconut source)
                ce = _coconut_match_set_name_ce  #529 (line in Coconut source)

                return (f"\n{toBoxDrawings(cmds, hist)}\n{show(simplify(ce))}\n")  #530 (line in Coconut source)

        if not _coconut_match_check_2:  #532 (line in Coconut source)
            if _coconut_match_args_len == 3:  #532 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #532 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, VTrue if TYPE_CHECKING or _coconut_type(VTrue) is _coconut_type else _coconut_checkable(VTrue)):  #532 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, VTrue, 'VTrue', 0)  # type: _coconut_matched_fields  #532 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #532 (line in Coconut source)
                        if not _coconut_match_kwargs:  #532 (line in Coconut source)
                            _coconut_match_check_2 = True  #532 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #532 (line in Coconut source)
                        _coconut_match_check_2 = None  #532 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, VTrue, 'VTrue', 0, ())  #532 (line in Coconut source)
            if _coconut_match_check_2:  #532 (line in Coconut source)

                return ""  #532 (line in Coconut source)



        if not _coconut_match_check_2:  #527 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _problem', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #527 (line in Coconut source)




if TYPE_CHECKING:  #535 (line in Coconut source)
    @_coconut_tco  #535 (line in Coconut source)
    def simplify(ce: Counterexample) -> Counterexample:  #535 (line in Coconut source)
        """
    simplify :: Counterexample -> Counterexample
    -- why linearise doesn't hold, without where in all of the orders that is
    """  #535 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Fst, 'Fst', 1)  # type: _coconut_matched_fields  #541 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, AnnotateC, 'AnnotateC', 2)  # type: _coconut_matched_fields  #541 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, BotC, 'BotC', 0)  # type: _coconut_matched_fields  #541 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Snd, 'Snd', 1)  # type: _coconut_matched_fields  #542 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ExistsC, 'ExistsC', 2)  # type: _coconut_matched_fields  #543 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, ExistsC, 'ExistsC', 2)  # type: _coconut_matched_fields  #544 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Fst, 'Fst', 1)  # type: _coconut_matched_fields  #544 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, ExistsC, 'ExistsC', 2)  # type: _coconut_matched_fields  #545 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Fst, 'Fst', 1)  # type: _coconut_matched_fields  #545 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, ExistsC, 'ExistsC', 2)  # type: _coconut_matched_fields  #546 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Snd, 'Snd', 1)  # type: _coconut_matched_fields  #546 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(BotC, _coconut.typing.cast(BotC, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #541 (line in Coconut source)
        if _coconut.isinstance(ce, Fst) and _coconut.bool():  #541 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Fst)(ce))[0]  #541 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, AnnotateC)  #541 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(AnnotateC)(_coconut_case_item_1))[1]  #541 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #541 (line in Coconut source)
            note = _coconut.data_fields_tuple(_coconut.fields_of(AnnotateC)(_coconut_case_item_1))[0]  #541 (line in Coconut source)
            return AnnotateC(note, BotC())  #541 (line in Coconut source)
        if _coconut.isinstance(ce, Snd):  #542 (line in Coconut source)
            _coconut_case_ce_0 = _coconut_sentinel  #542 (line in Coconut source)
            return simplify(_coconut_case_ce_0)  #542 (line in Coconut source)
        if _coconut.isinstance(ce, ExistsC) and _coconut.bool():  #543 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(ExistsC)(ce))[1]  #543 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #543 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 0  #543 (line in Coconut source)
            return BotC()  #543 (line in Coconut source)
        if _coconut.isinstance(ce, ExistsC) and _coconut.bool():  #544 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(ExistsC)(ce))[1]  #544 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #544 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 1  #544 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #544 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Fst)  #544 (line in Coconut source)
            _coconut_case_ce_1 = _coconut.data_fields_tuple(_coconut.fields_of(Fst)(_coconut_case_item_5))[0]  #544 (line in Coconut source)
            return _coconut_case_ce_1  #544 (line in Coconut source)
        if _coconut.isinstance(ce, ExistsC) and _coconut.bool():  #545 (line in Coconut source)
            over = _coconut_sentinel  #545 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(ExistsC)(ce))[1]  #545 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #545 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) >= 1  #545 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #545 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Fst)  #545 (line in Coconut source)
            _coconut_case_ce_2 = _coconut.data_fields_tuple(_coconut.fields_of(Fst)(_coconut_case_item_7))[0]  #545 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_6)[1:]  #545 (line in Coconut source)
            return EitherC(_coconut_case_ce_2, simplify(ExistsC(over, rest)))  #545 (line in Coconut source)
        if _coconut.isinstance(ce, ExistsC) and _coconut.bool():  #546 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(ExistsC)(ce))[1]  #546 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #546 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) >= 1  #546 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #546 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, Snd)  #546 (line in Coconut source)
            _coconut_case_ce_3 = _coconut.data_fields_tuple(_coconut.fields_of(Snd)(_coconut_case_item_9))[0]  #546 (line in Coconut source)
            return simplify(_coconut_case_ce_3)  #546 (line in Coconut source)
        _coconut_case_ce_4 = _coconut_sentinel  #547 (line in Coconut source)
        return _coconut_case_ce_4  #547 (line in Coconut source)


else:  #535 (line in Coconut source)
    @_coconut_tco  #535 (line in Coconut source)
    @_coconut_match_params('0 ce', {"ce": 'Counterexample', "return": 'Counterexample'})  #535 (line in Coconut source)
    def simplify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #535 (line in Coconut source)
        """
    simplify :: Counterexample -> Counterexample
    -- why linearise doesn't hold, without where in all of the orders that is
    """  #535 (line in Coconut source)
        while True:  #535 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #535 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #535 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #535 (line in Coconut source)
            if not TYPE_CHECKING:  #535 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_temp_19 = _coconut_sentinel  #535 (line in Coconut source)
            if not _coconut_match_check_3:  #541 (line in Coconut source)
                if _coconut_match_args_len == 1:  #541 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #541 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Fst if TYPE_CHECKING or _coconut_type(Fst) is _coconut_type else _coconut_checkable(Fst)):  #541 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Fst, 'Fst', 1)  # type: _coconut_matched_fields  #541 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #541 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_21[0]  #541 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_22, AnnotateC if TYPE_CHECKING or _coconut_type(AnnotateC) is _coconut_type else _coconut_checkable(AnnotateC)):  #541 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, AnnotateC, 'AnnotateC', 2)  # type: _coconut_matched_fields  #541 (line in Coconut source)
                                if _coconut_match_temp_23 is not None:  #541 (line in Coconut source)
                                    _coconut_match_set_name_note = _coconut_match_temp_23[0]  #541 (line in Coconut source)
                                    _coconut_match_temp_24 = _coconut_match_temp_23[1]  #541 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_24, BotC if TYPE_CHECKING or _coconut_type(BotC) is _coconut_type else _coconut_checkable(BotC)):  #541 (line in Coconut source)
                                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, BotC, 'BotC', 0)  # type: _coconut_matched_fields  #541 (line in Coconut source)
                                        if _coconut_match_temp_25 is not None:  #541 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #541 (line in Coconut source)
                                                _coconut_match_check_3 = True  #541 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #541 (line in Coconut source)
                                            _coconut_match_check_3 = None  #541 (line in Coconut source)
                                            _coconut_match_left_out_2 = (_coconut_match_temp_24, BotC, 'BotC', 0, ())  #541 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #541 (line in Coconut source)
                                    _coconut_match_check_3 = None  #541 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_22, AnnotateC, 'AnnotateC', 2, ())  #541 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #541 (line in Coconut source)
                            _coconut_match_check_3 = None  #541 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_20, Fst, 'Fst', 1, ())  #541 (line in Coconut source)
                if _coconut_match_check_3:  #541 (line in Coconut source)
                    note = _coconut_match_set_name_note  #541 (line in Coconut source)

                    return _coconut_tail_call_of(AnnotateC)(note, BotC())  #541 (line in Coconut source)

            if not _coconut_match_check_3:  #542 (line in Coconut source)
                if _coconut_match_args_len == 1:  #542 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #542 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Snd if TYPE_CHECKING or _coconut_type(Snd) is _coconut_type else _coconut_checkable(Snd)):  #542 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Snd, 'Snd', 1)  # type: _coconut_matched_fields  #542 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #542 (line in Coconut source)
                            _coconut_match_set_name_ce = _coconut_match_temp_27[0]  #542 (line in Coconut source)
                            if not _coconut_match_kwargs:  #542 (line in Coconut source)
                                _coconut_match_check_3 = True  #542 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #542 (line in Coconut source)
                            _coconut_match_check_3 = None  #542 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_26, Snd, 'Snd', 1, ())  #542 (line in Coconut source)
                if _coconut_match_check_3:  #542 (line in Coconut source)
                    ce = _coconut_match_set_name_ce  #542 (line in Coconut source)

                    try:  #542 (line in Coconut source)
                        _coconut_tre_check_0 = simplify is _coconut_recursive_func_1  #542 (line in Coconut source)
                    except _coconut.NameError:  #542 (line in Coconut source)
                        _coconut_tre_check_0 = False  #542 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #542 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (ce,), {}  #542 (line in Coconut source)
                        continue  #542 (line in Coconut source)
                    else:  #542 (line in Coconut source)
                        return _coconut_tail_call_of(simplify)(ce)  #542 (line in Coconut source)


            if not _coconut_match_check_3:  #543 (line in Coconut source)
                if not TYPE_CHECKING:  #543 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], ExistsC if TYPE_CHECKING or _coconut_type(ExistsC) is _coconut_type else _coconut_checkable(ExistsC))) if _coconut_match_args_len == 1 else False  #543 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #543 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #543 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[0]  #543 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_28, ExistsC if TYPE_CHECKING or _coconut_type(ExistsC) is _coconut_type else _coconut_checkable(ExistsC))):  #543 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_28, ExistsC, 'ExistsC', 2)  # type: _coconut_matched_fields  #543 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #543 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut_match_temp_18[1]  #543 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 0):  #543 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #543 (line in Coconut source)
                                        _coconut_match_check_3 = True  #543 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #543 (line in Coconut source)
                                _coconut_match_check_3 = None  #543 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_28, ExistsC, 'ExistsC', 2, ())  #543 (line in Coconut source)
                    if _coconut_match_check_3:  #543 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #543 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ExistsC(_, []))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #543 (line in Coconut source)

                        return _coconut_tail_call_of(BotC)()  #543 (line in Coconut source)

            if not _coconut_match_check_3:  #544 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #544 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #544 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_args[0]  #544 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_30, ExistsC if TYPE_CHECKING or _coconut_type(ExistsC) is _coconut_type else _coconut_checkable(ExistsC))):  #544 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, ExistsC, 'ExistsC', 2) if TYPE_CHECKING or _coconut_match_temp_18 is not _coconut_match_temp_30 else _coconut_match_temp_30  # type: _coconut_matched_fields  #544 (line in Coconut source)
                            if _coconut_match_temp_31 is not None:  #544 (line in Coconut source)
                                _coconut_match_temp_32 = _coconut_match_temp_31[1]  #544 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 1):  #544 (line in Coconut source)
                                    _coconut_match_temp_33 = _coconut_match_temp_32[0]  #544 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_33, Fst if TYPE_CHECKING or _coconut_type(Fst) is _coconut_type else _coconut_checkable(Fst)):  #544 (line in Coconut source)
                                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_33, Fst, 'Fst', 1)  # type: _coconut_matched_fields  #544 (line in Coconut source)
                                        if _coconut_match_temp_19 is not None:  #544 (line in Coconut source)
                                            _coconut_match_set_name_ce = _coconut_match_temp_19[0]  #544 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #544 (line in Coconut source)
                                                _coconut_match_check_3 = True  #544 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #544 (line in Coconut source)
                                            _coconut_match_check_3 = None  #544 (line in Coconut source)
                                            _coconut_match_left_out_2 = (_coconut_match_temp_33, Fst, 'Fst', 1, ())  #544 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #544 (line in Coconut source)
                                _coconut_match_check_3 = None  #544 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_30, ExistsC, 'ExistsC', 2, ())  #544 (line in Coconut source)
                    if _coconut_match_check_3:  #544 (line in Coconut source)
                        ce = _coconut_match_set_name_ce  #544 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #544 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ExistsC(_, [Fst(ce)]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #544 (line in Coconut source)

                        return ce  #544 (line in Coconut source)

            if not _coconut_match_check_3:  #545 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #545 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #545 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_args[0]  #545 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_34, ExistsC if TYPE_CHECKING or _coconut_type(ExistsC) is _coconut_type else _coconut_checkable(ExistsC))):  #545 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, ExistsC, 'ExistsC', 2) if TYPE_CHECKING or _coconut_match_temp_18 is not _coconut_match_temp_34 else _coconut_match_temp_34  # type: _coconut_matched_fields  #545 (line in Coconut source)
                            if _coconut_match_temp_35 is not None:  #545 (line in Coconut source)
                                _coconut_match_set_name_over = _coconut_match_temp_35[0]  #545 (line in Coconut source)
                                _coconut_match_temp_36 = _coconut_match_temp_35[1]  #545 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) >= 1):  #545 (line in Coconut source)
                                    _coconut_match_temp_37 = _coconut_match_temp_36[0]  #545 (line in Coconut source)
                                    if (not TYPE_CHECKING and _coconut_match_temp_19 is _coconut_match_temp_37 or _coconut.isinstance(_coconut_match_temp_37, Fst if TYPE_CHECKING or _coconut_type(Fst) is _coconut_type else _coconut_checkable(Fst))):  #545 (line in Coconut source)
                                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Fst, 'Fst', 1) if TYPE_CHECKING or _coconut_match_temp_19 is not _coconut_match_temp_37 else _coconut_match_temp_37  # type: _coconut_matched_fields  #545 (line in Coconut source)
                                        _coconut_match_temp_39 = _coconut.list(_coconut_match_temp_36)[1:]  #545 (line in Coconut source)
                                        if _coconut_match_temp_38 is not None:  #545 (line in Coconut source)
                                            _coconut_match_set_name_ce = _coconut_match_temp_38[0]  #545 (line in Coconut source)
                                            _coconut_match_set_name_rest = _coconut_match_temp_39  #545 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #545 (line in Coconut source)
                                                _coconut_match_check_3 = True  #545 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #545 (line in Coconut source)
                                            _coconut_match_check_3 = None  #545 (line in Coconut source)
                                            _coconut_match_left_out_2 = (_coconut_match_temp_37, Fst, 'Fst', 1, ())  #545 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #545 (line in Coconut source)
                                _coconut_match_check_3 = None  #545 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_34, ExistsC, 'ExistsC', 2, ())  #545 (line in Coconut source)
                    if _coconut_match_check_3:  #545 (line in Coconut source)
                        over = _coconut_match_set_name_over  #545 (line in Coconut source)
                        ce = _coconut_match_set_name_ce  #545 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #545 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #545 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ExistsC(over, [Fst(ce)] + rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #545 (line in Coconut source)

                        return _coconut_tail_call_of(EitherC)(ce, simplify(ExistsC(over, rest)))  #545 (line in Coconut source)

            if not _coconut_match_check_3:  #546 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #546 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #546 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_args[0]  #546 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_40, ExistsC if TYPE_CHECKING or _coconut_type(ExistsC) is _coconut_type else _coconut_checkable(ExistsC))):  #546 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, ExistsC, 'ExistsC', 2) if TYPE_CHECKING or _coconut_match_temp_18 is not _coconut_match_temp_40 else _coconut_match_temp_40  # type: _coconut_matched_fields  #546 (line in Coconut source)
                            if _coconut_match_temp_41 is not None:  #546 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_temp_41[1]  #546 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) >= 1):  #546 (line in Coconut source)
                                    _coconut_match_temp_43 = _coconut_match_temp_42[0]  #546 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_43, Snd if TYPE_CHECKING or _coconut_type(Snd) is _coconut_type else _coconut_checkable(Snd)):  #546 (line in Coconut source)
                                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Snd, 'Snd', 1)  # type: _coconut_matched_fields  #546 (line in Coconut source)
                                        if _coconut_match_temp_44 is not None:  #546 (line in Coconut source)
                                            _coconut_match_set_name_ce = _coconut_match_temp_44[0]  #546 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #546 (line in Coconut source)
                                                _coconut_match_check_3 = True  #546 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #546 (line in Coconut source)
                                            _coconut_match_check_3 = None  #546 (line in Coconut source)
                                            _coconut_match_left_out_2 = (_coconut_match_temp_43, Snd, 'Snd', 1, ())  #546 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #546 (line in Coconut source)
                                _coconut_match_check_3 = None  #546 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_40, ExistsC, 'ExistsC', 2, ())  #546 (line in Coconut source)
                    if _coconut_match_check_3:  #546 (line in Coconut source)
                        ce = _coconut_match_set_name_ce  #546 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #546 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ExistsC(_, [Snd(ce)] + _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #546 (line in Coconut source)

                        try:  #546 (line in Coconut source)
                            _coconut_tre_check_0 = simplify is _coconut_recursive_func_1  #546 (line in Coconut source)
                        except _coconut.NameError:  #546 (line in Coconut source)
                            _coconut_tre_check_0 = False  #546 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #546 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (ce,), {}  #546 (line in Coconut source)
                            continue  #546 (line in Coconut source)
                        else:  #546 (line in Coconut source)
                            return _coconut_tail_call_of(simplify)(ce)  #546 (line in Coconut source)


            if not _coconut_match_check_3:  #547 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ce" in _coconut_match_kwargs)):  #547 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ce")  #547 (line in Coconut source)
                    _coconut_match_set_name_ce = _coconut_match_temp_45  #547 (line in Coconut source)
                    if not _coconut_match_kwargs:  #547 (line in Coconut source)
                        _coconut_match_check_3 = True  #547 (line in Coconut source)
                if _coconut_match_check_3:  #547 (line in Coconut source)
                    ce = _coconut_match_set_name_ce  #547 (line in Coconut source)

                    return ce  #547 (line in Coconut source)



            if not _coconut_match_check_3:  #535 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def simplify', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #535 (line in Coconut source)
            return None  #535 (line in Coconut source)

    _coconut_recursive_func_1 = simplify  #535 (line in Coconut source)



def toBoxDrawings(cmds: _Parallel, hist: History[T.Any, T.Any]) -> str:  #550 (line in Coconut source)
    """
    toBoxDrawings :: ParallelCommands cmd resp -> History cmd resp -> Doc ann
    -- a picture of a history, with each thread's commands in a column
    """  #554 (line in Coconut source)
    _coconut_where_known_0 = [  #572 (line in Coconut source)
        var  #573 (line in Coconut source)
        for thread in [cmds.prefix, *flatten(cmds.suffixes)]  #574 (line in Coconut source)
        for c in thread.unCommands  #575 (line in Coconut source)
        for var in getUsedVars(c.command)]  #576 (line in Coconut source)
    _coconut_where_problems_0 = [  #578 (line in Coconut source)
        event.thrown for _, event in hist.unHistory if (isinstance)(event, Exception)]  #579 (line in Coconut source)
    _coconut_where_numbered_0 = [(  #581 (line in Coconut source)
            pid,  #583 (line in Coconut source)
            Exception(f"Exception {_exceptions(hist.unHistory[:i])}") if (  #584 (line in Coconut source)
                (isinstance)(event, Exception))  #585 (line in Coconut source)
            else event)  #586 (line in Coconut source)
        for i, (pid, event) in enumerate(hist.unHistory)]  #588 (line in Coconut source)


    return "\n".join([  #555 (line in Coconut source)
        *exec_(  #556 (line in Coconut source)
            [_told(_coconut_where_known_0, event) for pid, event in _coconut_where_numbered_0 if pid == Pid(0)], [(  #557 (line in Coconut source)
                    Open() if (isinstance)(event, Invocation) else Close(),  #560 (line in Coconut source)
                    pid.unPid,  #561 (line in Coconut source)
                    _told(_coconut_where_known_0, event))  #562 (line in Coconut source)
                for pid, event in  #564 (line in Coconut source)
                _coconut_where_numbered_0 if pid != Pid(0)],  #565 (line in Coconut source)
            max(_coconut.map(len, cmds.suffixes), default=1)),  #567 (line in Coconut source)
        "",  #569 (line in Coconut source)
        *(f"Exception {i}:\n{problem}\n" for i, problem in enumerate(_coconut_where_problems_0))])  #570 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBoxDrawings)  #550 (line in Coconut source)


def _exceptions(events: _coconut.typing.Sequence[T.Any]) -> int:  #592 (line in Coconut source)
    return sum(((isinstance)(event, Exception) for _, event in events))  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exceptions)  #592 (line in Coconut source)


if TYPE_CHECKING:  #596 (line in Coconut source)
    @_coconut_tco  #596 (line in Coconut source)
    def _told(known: T.List[T.Any], event: HistoryEvent[T.Any, T.Any]) -> str:  #596 (line in Coconut source)
        """What's in the box of an event. A command's references are only named if they're used later."""  #596 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #596 (line in Coconut source)
            if _coconut.isinstance(event, _coconut.unhandled_data_type(Invocation, 2)[0] or Invocation) or _coconut.isinstance(event, _coconut.unhandled_data_type(Response, 1)[0] or Response) or _coconut.isinstance(event, _coconut.unhandled_data_type(Exception, 1)[0] or Exception):  #596 (line in Coconut source)
                pass  #596 (line in Coconut source)
            else:  #596 (line in Coconut source)
                _coconut.match_must_be_total(event)  #596 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Invocation, 'Invocation', 2)  # type: _coconut_matched_fields  #599 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Response, 'Response', 1)  # type: _coconut_matched_fields  #604 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Exception, 'Exception', 1)  # type: _coconut_matched_fields  #605 (line in Coconut source)
        if _coconut.isinstance(event, Invocation):  #599 (line in Coconut source)
            cmd = _coconut.data_fields_tuple(_coconut.fields_of(Invocation)(event))[0]  #599 (line in Coconut source)
            vars_ = _coconut.data_fields_tuple(_coconut.fields_of(Invocation)(event))[1]  #599 (line in Coconut source)
            return (f"{show(list(vars_))} ← {show(cmd)}"  #600 (line in Coconut source)
                if all((var in known for var in vars_))  #601 (line in Coconut source)
                else show(cmd))  #602 (line in Coconut source)
        if _coconut.isinstance(event, Response):  #604 (line in Coconut source)
            resp = _coconut.data_fields_tuple(_coconut.fields_of(Response)(event))[0]  #604 (line in Coconut source)
            return show(resp)  #604 (line in Coconut source)
        if _coconut.isinstance(event, Exception):  #605 (line in Coconut source)
            problem = _coconut.data_fields_tuple(_coconut.fields_of(Exception)(event))[0]  #605 (line in Coconut source)
            return problem  #605 (line in Coconut source)


        # Which commands there are:


        raise _coconut.NotImplementedError  #596 (line in Coconut source)
else:  #596 (line in Coconut source)
    @_coconut_tco  #596 (line in Coconut source)
    @_coconut_match_params('2 known, event', {"known": 'T.List[T.Any]', "event": 'HistoryEvent[T.Any, T.Any]', "return": 'str'})  #596 (line in Coconut source)
    def _told(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #596 (line in Coconut source)
        """What's in the box of an event. A command's references are only named if they're used later."""  #596 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #596 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #596 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #596 (line in Coconut source)
        if not _coconut_match_check_4:  #599 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("known" not in _coconut_match_kwargs):  #599 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_args[0]  #599 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #599 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Invocation if TYPE_CHECKING or _coconut_type(Invocation) is _coconut_type else _coconut_checkable(Invocation)):  #599 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Invocation, 'Invocation', 2)  # type: _coconut_matched_fields  #599 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #599 (line in Coconut source)
                        _coconut_match_set_name_cmd = _coconut_match_temp_47[0]  #599 (line in Coconut source)
                        _coconut_match_set_name_vars_ = _coconut_match_temp_47[1]  #599 (line in Coconut source)
                        if not _coconut_match_kwargs:  #599 (line in Coconut source)
                            _coconut_match_check_4 = True  #599 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #599 (line in Coconut source)
                        _coconut_match_check_4 = None  #599 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_46, Invocation, 'Invocation', 2, ())  #599 (line in Coconut source)
            if _coconut_match_check_4:  #599 (line in Coconut source)
                known = _coconut_match_set_name_known  #599 (line in Coconut source)
                cmd = _coconut_match_set_name_cmd  #599 (line in Coconut source)
                vars_ = _coconut_match_set_name_vars_  #599 (line in Coconut source)

                if all((var in known for var in vars_)):  #601 (line in Coconut source)
                    return f"{show(list(vars_))} ← {show(cmd)}"  #600 (line in Coconut source)
                return _coconut_tail_call_of(show)(cmd)  #602 (line in Coconut source)

        if not _coconut_match_check_4:  #604 (line in Coconut source)
            if _coconut_match_args_len == 2:  #604 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #604 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Response if TYPE_CHECKING or _coconut_type(Response) is _coconut_type else _coconut_checkable(Response)):  #604 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, Response, 'Response', 1)  # type: _coconut_matched_fields  #604 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #604 (line in Coconut source)
                        _coconut_match_set_name_resp = _coconut_match_temp_49[0]  #604 (line in Coconut source)
                        if not _coconut_match_kwargs:  #604 (line in Coconut source)
                            _coconut_match_check_4 = True  #604 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #604 (line in Coconut source)
                        _coconut_match_check_4 = None  #604 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_48, Response, 'Response', 1, ())  #604 (line in Coconut source)
            if _coconut_match_check_4:  #604 (line in Coconut source)
                resp = _coconut_match_set_name_resp  #604 (line in Coconut source)

                return _coconut_tail_call_of(show)(resp)  #604 (line in Coconut source)

        if not _coconut_match_check_4:  #605 (line in Coconut source)
            if _coconut_match_args_len == 2:  #605 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #605 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Exception if TYPE_CHECKING or _coconut_type(Exception) is _coconut_type else _coconut_checkable(Exception)):  #605 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, Exception, 'Exception', 1)  # type: _coconut_matched_fields  #605 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #605 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_51[0]  #605 (line in Coconut source)
                        if not _coconut_match_kwargs:  #605 (line in Coconut source)
                            _coconut_match_check_4 = True  #605 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #605 (line in Coconut source)
                        _coconut_match_check_4 = None  #605 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_50, Exception, 'Exception', 1, ())  #605 (line in Coconut source)
            if _coconut_match_check_4:  #605 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #605 (line in Coconut source)

                return problem  #605 (line in Coconut source)






        if not _coconut_match_check_4:  #596 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _told', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #596 (line in Coconut source)




@_coconut_tco  #611 (line in Coconut source)
def _names(cmds: _Parallel) -> _Commands:  #611 (line in Coconut source)
    """All of the commands, one after another."""  #612 (line in Coconut source)
    return _coconut_tail_call_of(Commands)([  #613 (line in Coconut source)
        c for thread in [cmds.prefix, *flatten(cmds.suffixes)] for c in thread.unCommands])  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #611 (line in Coconut source)


@_coconut_tco  #618 (line in Coconut source)
def commandNamesParallel(cmds: _Parallel) -> T.List[(_coconut.typing.Tuple[str, int])]:  #618 (line in Coconut source)
    """
    commandNamesParallel :: CommandNames cmd => ParallelCommands cmd resp -> [(String, Int)]
    """  #621 (line in Coconut source)
    return _coconut_tail_call_of(commandNames)(_names(cmds))  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commandNamesParallel)  #618 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def checkCommandNamesParallel(cmds: _Parallel, prop: T.Any) -> Property:  #625 (line in Coconut source)
    """
    checkCommandNamesParallel ::
        CommandNames cmd => ParallelCommands cmd resp -> Property -> Property
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)("Commands", [name for name, _ in commandNamesParallel(cmds)], prop)  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCommandNamesParallel)  #625 (line in Coconut source)


@_coconut_tco  #633 (line in Coconut source)
def coverCommandNamesParallel(cmds: _Parallel, prop: T.Any) -> Property:  #633 (line in Coconut source)
    """
    coverCommandNamesParallel ::
        CommandNames cmd => ParallelCommands cmd resp -> Property -> Property
    """  #637 (line in Coconut source)
    return _coconut_tail_call_of(cover)(1, coversAll(_names(cmds).unCommands), "coverage", prop)  #638 (line in Coconut source)


#: the functions for any number of threads
if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverCommandNamesParallel)  #633 (line in Coconut source)


shrinkNParallelCommands = shrinkParallelCommands  #642 (line in Coconut source)
shrinkAndValidateNParallel = shrinkAndValidateParallel  #643 (line in Coconut source)
runNParallelCommands = runParallelCommands  #644 (line in Coconut source)
runNParallelCommands_ = runParallelCommands_  #645 (line in Coconut source)
prettyNParallelCommands = prettyParallelCommands  #646 (line in Coconut source)


__all__ = [  #649 (line in Coconut source)
    "forAllParallelCommands",  #650 (line in Coconut source)
    "forAllParallelCommandsNTimes",  #651 (line in Coconut source)
    "forAllNParallelCommands",  #652 (line in Coconut source)
    "forAllNParallelCommandsNTimes",  #653 (line in Coconut source)
    "generateParallelCommands",  #654 (line in Coconut source)
    "generateNParallelCommands",  #655 (line in Coconut source)
    "parallelSafe",  #656 (line in Coconut source)
    "advanceModel",  #657 (line in Coconut source)
    "shrinkParallelCommands",  #658 (line in Coconut source)
    "shrinkAndValidateParallel",  #659 (line in Coconut source)
    "runParallelCommands",  #660 (line in Coconut source)
    "runParallelCommands_",  #661 (line in Coconut source)
    "linearise",  #662 (line in Coconut source)
    "prettyParallelCommands",  #663 (line in Coconut source)
    "simplify",  #664 (line in Coconut source)
    "toBoxDrawings",  #665 (line in Coconut source)
    "commandNamesParallel",  #666 (line in Coconut source)
    "checkCommandNamesParallel",  #667 (line in Coconut source)
    "coverCommandNamesParallel",  #668 (line in Coconut source)
    "shrinkNParallelCommands",  #669 (line in Coconut source)
    "shrinkAndValidateNParallel",  #670 (line in Coconut source)
    "runNParallelCommands",  #671 (line in Coconut source)
    "runNParallelCommands_",  #672 (line in Coconut source)
    "prettyNParallelCommands"]  #673 (line in Coconut source)
