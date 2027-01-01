#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4fb432f6

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/StateMachine/Sequential.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.StateMachine.Sequential: running commands one after another.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from prelude.base.classes import seqM  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.foldable import toList  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import putStrLn  #11 (line in Coconut source)
from prelude.base.read import read  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.deriving import constructors_of  # NOQA (private)  #26 (line in Coconut source)
from prelude.base.deriving import _union_of  # NOQA (private)  #26 (line in Coconut source)
from prelude.base.windows import write_report  #27 (line in Coconut source)
from prelude.Control.Exception import displayException  #28 (line in Coconut source)
from prelude.Control.Exception import mask  #28 (line in Coconut source)
from prelude.Control.Exception import onException  #28 (line in Coconut source)
from prelude.Control.Exception.Safe import tryAny  #29 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Both  #30 (line in Coconut source)
from prelude.Data.Algorithm.Diff import First  #30 (line in Coconut source)
from prelude.Data.Algorithm.Diff import getDiff  #30 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Second  #30 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #31 (line in Coconut source)
from prelude.Data.IORef import IORef  #31 (line in Coconut source)
from prelude.Data.IORef import newIORef  #31 (line in Coconut source)
from prelude.Data.IORef import readIORef  #31 (line in Coconut source)
from prelude.Data.List import replicate  #32 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #33 (line in Coconut source)
from prelude.Data.Text.IO.Utf8 import readFile  #34 (line in Coconut source)
from prelude.Data.Text.IO.Utf8 import writeFile  #34 (line in Coconut source)
from prelude.Data.Time import defaultTimeLocale  #35 (line in Coconut source)
from prelude.Data.Time import formatTime  #35 (line in Coconut source)
from prelude.Data.Time import getZonedTime  #35 (line in Coconut source)
from prelude.System.Directory import createDirectoryIfMissing  #36 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #37 (line in Coconut source)
from prelude.System.Random import randomRIO  #38 (line in Coconut source)
from prelude.Test.QuickCheck import asGen  #39 (line in Coconut source)
from prelude.Test.QuickCheck import cover  #39 (line in Coconut source)
from prelude.Test.QuickCheck import forAllShrinkShow  #39 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #39 (line in Coconut source)
from prelude.Test.QuickCheck import labelledExamplesWith  #39 (line in Coconut source)
from prelude.Test.QuickCheck import once  #39 (line in Coconut source)
from prelude.Test.QuickCheck import Property  #39 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #39 (line in Coconut source)
from prelude.Test.QuickCheck import tabulate  #39 (line in Coconut source)
from prelude.Test.QuickCheck import whenFail  #39 (line in Coconut source)
from prelude.Test.QuickCheck.Monadic import PropertyM  #51 (line in Coconut source)
from prelude.Test.QuickCheck.Monadic import run  #51 (line in Coconut source)
from prelude.Test.StateMachine.Labelling import Event  #52 (line in Coconut source)
from prelude.Test.StateMachine.Labelling import execCmds  #52 (line in Coconut source)
from prelude.Test.StateMachine.Logic import boolean  #53 (line in Coconut source)
from prelude.Test.StateMachine.Logic import Logic  #53 (line in Coconut source)
from prelude.Test.StateMachine.Logic import logic  #53 (line in Coconut source)
from prelude.Test.StateMachine.Logic import VFalse  #53 (line in Coconut source)
from prelude.Test.StateMachine.Logic import VTrue  #53 (line in Coconut source)
from prelude.Test.StateMachine.Types import Command  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Commands  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Counter  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Crash  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Done  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Environment  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Exception  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import ExceptionThrown  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import getUsedVars  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import History  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import InvariantBroken  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Invocation  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import makeOperations  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import mkModel  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import MockSemanticsMismatch  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import newCounter  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Ok  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Operation  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Pid  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import PostconditionFailed  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import PreconditionFailed  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Reason  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import reify  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Response  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import runGenSym  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import StateMachine  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Symbolic  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types import Var  #54 (line in Coconut source)
from prelude.Test.StateMachine.Types.Rank2 import references  #60 (line in Coconut source)
from prelude.Test.StateMachine.Types.Rank2 import traverse  #60 (line in Coconut source)
from prelude.Test.StateMachine.Utils import collects  #61 (line in Coconut source)
from prelude.Test.StateMachine.Utils import DontShrink  #61 (line in Coconut source)
from prelude.Test.StateMachine.Utils import inSequence  #61 (line in Coconut source)
from prelude.Test.StateMachine.Utils import MustShrink  #61 (line in Coconut source)
from prelude.Test.StateMachine.Utils import ShouldShrink  #61 (line in Coconut source)
from prelude.Test.StateMachine.Utils import suchThatEither  #61 (line in Coconut source)
from prelude.Test.StateMachine.Utils import whenFailM  #61 (line in Coconut source)
from prelude.Test.StateMachine.Utils import withoutSome  #61 (line in Coconut source)
from prelude.Text.Show.Pretty import ppShow  #71 (line in Coconut source)
from prelude.typevars import TypeForm  #72 (line in Coconut source)

if TYPE_CHECKING:  #74 (line in Coconut source)
    _Machine = _coconut.TypeAliasType("_Machine", 'StateMachine[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _Machine = _coconut_type_alias('_Machine', 'StateMachine[T.Any, T.Any, T.Any]', _coconut.globals())  #74 (line in Coconut source)

if TYPE_CHECKING:  #75 (line in Coconut source)
    _Commands = _coconut.TypeAliasType("_Commands", 'Commands[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    _Commands = _coconut_type_alias('_Commands', 'Commands[T.Any, T.Any]', _coconut.globals())  #75 (line in Coconut source)



# Making commands:


@_coconut_tco  #81 (line in Coconut source)
def forAllCommands(  #81 (line in Coconut source)
    sm: _Machine,  #82 (line in Coconut source)
    minSize: Maybe[int],  #83 (line in Coconut source)
    prop: _coconut.typing.Callable[[_Commands], T.Any]  #84 (line in Coconut source)
    ) -> Property:  #85 (line in Coconut source)
    """
    forAllCommands ::
        Testable prop =>
            StateMachine model cmd m resp -> Maybe Int -> (Commands cmd resp -> prop) -> Property
    -- for sequences of commands, with at least some number of them
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(generateCommands(sm, minSize), _coconut_partial(shrinkCommands, sm), ppShow, prop)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllCommands)  #81 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def existsCommands(  #95 (line in Coconut source)
    sm: _Machine,  #96 (line in Coconut source)
    gens: _coconut.typing.Iterable[(_coconut.typing.Callable[[T.Any], Gen[T.Any]])],  #97 (line in Coconut source)
    prop: _coconut.typing.Callable[[_Commands], T.Any]  #98 (line in Coconut source)
    ) -> Property:  #99 (line in Coconut source)
    """
    existsCommands ::
        Testable prop =>
            StateMachine model cmd m resp -> [model Symbolic -> Gen (cmd Symbolic)]
                -> (Commands cmd resp -> prop) -> Property
    -- for one sequence of commands, made by these generators
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(once)(forAllShrinkShow(_commands_from(sm, list(gens)), const(()), ppShow, prop))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(existsCommands)  #95 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def generateCommands(sm: _Machine, minSize: Maybe[int]=nothing) -> Gen[_Commands]:  #110 (line in Coconut source)
    """
    generateCommands :: StateMachine model cmd m resp -> Maybe Int -> Gen (Commands cmd resp)
    """  #113 (line in Coconut source)
    _coconut_where_least_0 = fromMaybe(0, minSize)  #117 (line in Coconut source)


    return _coconut_tail_call_of(Gen)(lambda size, rng: _commands_from(  #114 (line in Coconut source)
        sm, replicate(rng.randint(_coconut_where_least_0, size + _coconut_where_least_0), sm.generator)  #115 (line in Coconut source)
        ).run(size, rng))  #116 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateCommands)  #110 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _commands_from(sm: _Machine, gens: _coconut.typing.Sequence[T.Any]) -> Gen[_Commands]:  #120 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(  #121 (line in Coconut source)
        lambda size, rng: Commands(  #122 (line in Coconut source)
            _generated(sm, gens, size, rng, sm.initModel, newCounter, [])))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commands_from)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _generated(  #128 (line in Coconut source)
    sm: _Machine,  #129 (line in Coconut source)
    gens: _coconut.typing.Sequence[T.Any],  #130 (line in Coconut source)
    size: int,  #131 (line in Coconut source)
    rng: T.Any,  #132 (line in Coconut source)
    model: T.Any,  #133 (line in Coconut source)
    counter: Counter,  #134 (line in Coconut source)
    done: T.List[Command[T.Any, T.Any]]  #135 (line in Coconut source)
    ) -> T.List[Command[T.Any, T.Any]]:  #136 (line in Coconut source)
    """The commands so far, and one from each generator, unless one gives None instead."""  #137 (line in Coconut source)
    while True:  #128 (line in Coconut source)
        gen = gens[len(done)](model) if len(done) < len(gens) else None  #138 (line in Coconut source)
        if gen is None:  #139 (line in Coconut source)
            return done  #140 (line in Coconut source)
        cmd = either(  #141 (line in Coconut source)
            _coconut_partial(deadlockError, model, done),  #142 (line in Coconut source)
            ident,  #143 (line in Coconut source)
            suchThatEither(asGen(gen), _coconut_base_compose(_coconut_partial(sm.precondition, model), (boolean, 0, False))).run(size, rng))  #144 (line in Coconut source)
        resp, after = runGenSym(sm.mock(model, cmd), counter)  #146 (line in Coconut source)
        try:  #147 (line in Coconut source)
            _coconut_tre_check_0 = _generated is _coconut_recursive_func_0  #147 (line in Coconut source)
        except _coconut.NameError:  #147 (line in Coconut source)
            _coconut_tre_check_0 = False  #147 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #147 (line in Coconut source)
            (sm, gens, size, rng, model, counter, done,) = (  #147 (line in Coconut source)
                sm,  #148 (line in Coconut source)
                gens,  #149 (line in Coconut source)
                size,  #150 (line in Coconut source)
                rng,  #151 (line in Coconut source)
                sm.transition(model, cmd, resp),  #152 (line in Coconut source)
                after,  #153 (line in Coconut source)
                done + [Command(cmd, resp, getUsedVars(resp)),],)  #154 (line in Coconut source)
            continue  #147 (line in Coconut source)
        else:  #147 (line in Coconut source)
            return _coconut_tail_call_of(_generated)(  #147 (line in Coconut source)
                sm,  #148 (line in Coconut source)
                gens,  #149 (line in Coconut source)
                size,  #150 (line in Coconut source)
                rng,  #151 (line in Coconut source)
                sm.transition(model, cmd, resp),  #152 (line in Coconut source)
                after,  #153 (line in Coconut source)
                done + [Command(cmd, resp, getUsedVars(resp)),])  #154 (line in Coconut source)
        return None  #128 (line in Coconut source)


_coconut_recursive_func_0 = _generated  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generated)  #128 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def deadlockError(model: T.Any, generated: T.Any, examples: T.Any) -> T.Any:  #158 (line in Coconut source)
    """
    deadlockError :: model Symbolic -> [Command cmd resp] -> String -> b
    -- the error for when there's no command to go on with
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"""
A deadlock occurred while generating commands.
No precondition holds in the following model:

{_indented(model)}

The following commands have been generated so far:

{_indented(generated)}

Example commands generated whose precondition doesn't hold:

{_indented(examples)}
""")  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deadlockError)  #158 (line in Coconut source)


def _indented(x: T.Any) -> str:  #179 (line in Coconut source)
    return "\n".join(  #179 (line in Coconut source)
        ["    " + line for line in ppShow(x).splitlines()])  #180 (line in Coconut source)


# Shrinking them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #179 (line in Coconut source)


def shrinkCommands(sm: _Machine, cmds: _Commands) -> _coconut.typing.Iterable[_Commands]:  #187 (line in Coconut source)
    """
    shrinkCommands :: StateMachine model cmd m resp -> Commands cmd resp -> [Commands cmd resp]
    -- first with fewer commands, and then with one that's smaller, if they're still possible
    """  #191 (line in Coconut source)
    return (  #192 (line in Coconut source)
        found  #193 (line in Coconut source)
        for how, tried in [  #194 (line in Coconut source)
            *((DontShrink(), some) for some in withoutSome(list(cmds.unCommands))),  #195 (line in Coconut source)
            (MustShrink(), cmds.unCommands)]  #196 (line in Coconut source)
        for _, found in shrinkAndValidate(  #198 (line in Coconut source)
            sm, how, initValidateEnv(sm.initModel), Commands(tried)))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkCommands)  #187 (line in Coconut source)


_coconut_typevar_Model_0 = _coconut.typing.TypeVar("_coconut_typevar_Model_0", infer_variance=True)  #204 (line in Coconut source)
if TYPE_CHECKING:  #204 (line in Coconut source)
    class _coconut_data_fields_ValidateEnv(_coconut.typing.Tuple['_coconut_typevar_Model_0', 'T.Mapping[Var, Var]', 'Counter'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Model_0]):  #204 (line in Coconut source)
        __match_args__ = ('veModel', 'veScope', 'veCounter')  #204 (line in Coconut source)
        def __new__(cls,  #204 (line in Coconut source)
            veModel: '_coconut_typevar_Model_0',  #205 (line in Coconut source)
            veScope: 'T.Mapping[Var, Var]',  #206 (line in Coconut source)
            veCounter: 'Counter'):  #207 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #204 (line in Coconut source)
        @_coconut.property  #204 (line in Coconut source)
        def veModel(self) -> '_coconut_typevar_Model_0':  #204 (line in Coconut source)
            raise _coconut.NotImplementedError()  #204 (line in Coconut source)
        @_coconut.property  #204 (line in Coconut source)
        def veScope(self) -> 'T.Mapping[Var, Var]':  #204 (line in Coconut source)
            raise _coconut.NotImplementedError()  #204 (line in Coconut source)
        @_coconut.property  #204 (line in Coconut source)
        def veCounter(self) -> 'Counter':  #204 (line in Coconut source)
            raise _coconut.NotImplementedError()  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    class _coconut_data_fields_ValidateEnv(_coconut.NamedTuple("ValidateEnv", [("veModel", '_coconut_typevar_Model_0'), ("veScope", 'T.Mapping[Var, Var]'), ("veCounter", 'Counter')]), _coconut.typing.Generic[_coconut_typevar_Model_0]):  #204 (line in Coconut source)
        __slots__ = ()  #204 (line in Coconut source)
class ValidateEnv(_coconut_data_fields_ValidateEnv[_coconut_typevar_Model_0], _coconut.typing.Generic[_coconut_typevar_Model_0]):  #204 (line in Coconut source)
    """
    data ValidateEnv model = ValidateEnv
        {veModel :: model Symbolic, veScope :: Map Var Var, veCounter :: Counter}
    -- the model after the commands that have been looked at, and the new names of references
    """  #213 (line in Coconut source)


    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ('veModel', 'veScope', 'veCounter')  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        veModel: _coconut_typevar_Model_0  #204 (line in Coconut source)
        veScope: T.Mapping[Var, Var]  #204 (line in Coconut source)
        veCounter: Counter  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #204 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (veModel, veScope, veCounter,) = _coconut.data_field_getters(3)  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('veModel', 'veScope', 'veCounter'))  #204 (line in Coconut source)

_coconut_typevar_Model_1 = _coconut.typing.TypeVar("_coconut_typevar_Model_1", infer_variance=True)  #216 (line in Coconut source)

def initValidateEnv(model: _coconut_typevar_Model_1) -> ValidateEnv[_coconut_typevar_Model_1]:  #216 (line in Coconut source)
    """
    initValidateEnv :: model Symbolic -> ValidateEnv model
    """  #219 (line in Coconut source)
    return ValidateEnv(model, frozendict(), newCounter)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initValidateEnv)  #216 (line in Coconut source)


def shrinkAndValidate(  #223 (line in Coconut source)
    sm: _Machine,  #224 (line in Coconut source)
    how: ShouldShrink,  #225 (line in Coconut source)
    env: ValidateEnv[T.Any],  #226 (line in Coconut source)
    cmds: _Commands) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[ValidateEnv[T.Any], _Commands])]:  #227 (line in Coconut source)
    """
    shrinkAndValidate ::
        StateMachine model cmd m resp -> ShouldShrink -> ValidateEnv model -> Commands cmd resp
            -> [(ValidateEnv model, Commands cmd resp)]
    -- commands whose references have the names that they get in an environment, if there are such
    -- references and all of the preconditions hold
    """  #235 (line in Coconut source)
    return (  #236 (line in Coconut source)
        (after, Commands(found))  #237 (line in Coconut source)
        for after, found in inSequence(_coconut_partial(_validated, sm), how, env, list(cmds.unCommands)))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkAndValidate)  #223 (line in Coconut source)


def _validated(  #242 (line in Coconut source)
    sm: _Machine,  #243 (line in Coconut source)
    how: ShouldShrink,  #244 (line in Coconut source)
    env: ValidateEnv[T.Any],  #245 (line in Coconut source)
    c: Command[T.Any, T.Any]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[ValidateEnv[T.Any], Command[T.Any, T.Any]])]:  #246 (line in Coconut source)
    return (  #248 (line in Coconut source)
        _after(sm, env, c, cmd)  #249 (line in Coconut source)
        for renamed in toList(_renamed(env.veScope, c.command))  #250 (line in Coconut source)
        for cmd in (  #251 (line in Coconut source)
            sm.shrinker(env.veModel, renamed) if how == MustShrink() else (renamed,))  #252 (line in Coconut source)
        if boolean(sm.precondition(env.veModel, cmd)))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_validated)  #242 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def _renamed(scope: T.Mapping[Var, Var], cmd: T.Any) -> Maybe[T.Any]:  #258 (line in Coconut source)
    """A command with other names for its references, if they all have one."""  #259 (line in Coconut source)
    if references(cmd):  #263 (line in Coconut source)
        return _coconut_tail_call_of(traverse)(  #260 (line in Coconut source)
            lambda r: Just(Symbolic(scope[r.symbolicVar])) if r.symbolicVar in scope else nothing,  #261 (line in Coconut source)
            cmd)  #262 (line in Coconut source)
    return _coconut_tail_call_of(Just)(cmd)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_renamed)  #258 (line in Coconut source)


def _after(  #266 (line in Coconut source)
    sm: _Machine,  #267 (line in Coconut source)
    env: ValidateEnv[T.Any],  #268 (line in Coconut source)
    old: Command[T.Any, T.Any],  #269 (line in Coconut source)
    cmd: T.Any) -> (  #270 (line in Coconut source)
    _coconut.typing.Tuple[ValidateEnv[T.Any], Command[T.Any, T.Any]]):  #271 (line in Coconut source)
    """What a command leaves, in place of an old one, whose references now have the names of its own."""  #272 (line in Coconut source)
    _coconut_where_resp_0, _coconut_where_counter_0 = runGenSym(sm.mock(env.veModel, cmd), env.veCounter)  #281 (line in Coconut source)
    _coconut_where_found_0 = getUsedVars(_coconut_where_resp_0)  #282 (line in Coconut source)


    # Running them:


    #: the events so far, as nested pairs, with the last one first
    return (  #273 (line in Coconut source)
        ValidateEnv(  #274 (line in Coconut source)
            sm.transition(env.veModel, cmd, _coconut_where_resp_0),  #275 (line in Coconut source)
            frozendict({**env.veScope, **dict(zip(old.vars_, _coconut_where_found_0))}), _coconut_where_counter_0),  #276 (line in Coconut source)
        Command(cmd, _coconut_where_resp_0, _coconut_where_found_0))  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #266 (line in Coconut source)


if TYPE_CHECKING:  #289 (line in Coconut source)
    _Log = _coconut.TypeAliasType("_Log", 'IORef[T.Any]')  # type: _coconut.typing.TypeAlias  #289 (line in Coconut source)
else:  #289 (line in Coconut source)
    _Log = _coconut_type_alias('_Log', 'IORef[T.Any]', _coconut.globals())  #289 (line in Coconut source)



newLog: IO[_Log] = newIORef(())  #292 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #292 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def _logged(log: _Log, pid: Pid, event: T.Any) -> IO[Unit]:  #295 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef)(log, lambda events: (((pid, event), events), ()))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #295 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def getLog(log: _Log) -> IO[History[T.Any, T.Any]]:  #299 (line in Coconut source)
    """The history in a log."""  #300 (line in Coconut source)
    return _coconut_tail_call_of(readIORef(log).__fmap__)(lambda events: History([  #301 (line in Coconut source)
        found[0] for found in (takewhile)(bool, iterate(_coconut.operator.itemgetter((1)), events))  #302 (line in Coconut source)
        ][::-1]))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLog)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def runCommands(  #306 (line in Coconut source)
    sm: _Machine,  #307 (line in Coconut source)
    cmds: _Commands  #308 (line in Coconut source)
    ) -> PropertyM[(_coconut.typing.Tuple[History[T.Any, T.Any], T.Any, Reason])]:  #309 (line in Coconut source)
    """
    runCommands ::
        StateMachine model cmd m resp -> Commands cmd resp
            -> PropertyM m (History cmd resp, model Concrete, Reason)
    -- what happened, the model at the end, and Ok() or what went wrong
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(run)(runCommands_(sm, cmds))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCommands)  #306 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def runCommands_(  #319 (line in Coconut source)
    sm: _Machine,  #320 (line in Coconut source)
    cmds: _Commands  #321 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[History[T.Any, T.Any], T.Any, Reason])]:  #322 (line in Coconut source)
    """
    runCommands' ::
        StateMachine model cmd m resp -> Commands cmd resp
            -> m (History cmd resp, model Concrete, Reason)
    """  #327 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #328 (line in Coconut source)
        if TYPE_CHECKING:  #328 (line in Coconut source)
            log = _coconut.typing.cast(_coconut.typing.Any, None)  #328 (line in Coconut source)
        else:  #328 (line in Coconut source)
            try: log = _coconut_lambda_locals_0['log'] if 'log' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #328 (line in Coconut source)
            except _coconut.NameError: pass  #328 (line in Coconut source)
        if TYPE_CHECKING:  #328 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((state.concreteModel, reason)) for [reason, state] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #330 (line in Coconut source)
        else:  #328 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #328 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)
                if TYPE_CHECKING:  #328 (line in Coconut source)
                    _coconut_match_set_name_reason = _coconut.unmatched  #328 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut.unmatched  #328 (line in Coconut source)
                    reason = _coconut.unmatched  #330 (line in Coconut source)
                    state = _coconut.unmatched  #330 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #330 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #328 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((reason, state))', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #328 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #328 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((reason, state))', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_match_temp_0[0]  #328 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_0[1]  #328 (line in Coconut source)
                if _coconut_match_kwargs:  #328 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((reason, state))', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #328 (line in Coconut source)
                state = _coconut_match_set_name_state  #328 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #328 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((reason, state))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #328 (line in Coconut source)
                return (state.concreteModel, reason)  #330 (line in Coconut source)

        return _coconut_lambda_0  #328 (line in Coconut source)
    if TYPE_CHECKING:  #328 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((hist, model, reason)) for [hist, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [model, reason] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #331 (line in Coconut source)
    else:  #328 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #328 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)
            if TYPE_CHECKING:  #328 (line in Coconut source)
                _coconut_match_set_name_hist = _coconut.unmatched  #328 (line in Coconut source)
                _coconut_match_set_name_model = _coconut.unmatched  #328 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut.unmatched  #328 (line in Coconut source)
                hist = _coconut.unmatched  #331 (line in Coconut source)
                model = _coconut.unmatched  #331 (line in Coconut source)
                reason = _coconut.unmatched  #331 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #328 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((hist, (model, reason)))', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #328 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #328 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((hist, (model, reason)))', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)
            _coconut_match_set_name_hist = _coconut_match_temp_1[0]  #328 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_temp_1[1]  #328 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #328 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((hist, (model, reason)))', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)
            _coconut_match_set_name_model = _coconut_match_temp_2[0]  #328 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_match_temp_2[1]  #328 (line in Coconut source)
            if _coconut_match_kwargs:  #328 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((hist, (model, reason)))', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)
            hist = _coconut_match_set_name_hist  #328 (line in Coconut source)
            model = _coconut_match_set_name_model  #328 (line in Coconut source)
            reason = _coconut_match_set_name_reason  #328 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #328 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((hist, (model, reason)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #328 (line in Coconut source)
            return (hist, model, reason)  #331 (line in Coconut source)

    return _coconut_tail_call_of(withCleanup(sm, lambda log: (  #328 (line in Coconut source)
        executeCommands(sm, log, Pid(0), CheckEverything(), cmds, startingState(sm))  #329 (line in Coconut source)
        .__fmap__(((lambda _coconut_lambda_arg_0: ([((state.concreteModel, reason)) for [reason, state] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: log, )))))  #330 (line in Coconut source)
        )).__fmap__)(((lambda _coconut_lambda_arg_0: ([((hist, model, reason)) for [hist, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [model, reason] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCommands_)  #319 (line in Coconut source)


@do  #334 (line in Coconut source)
@_coconut_lazy_annotated  #335 (line in Coconut source)
async def withCleanup(  #335 (line in Coconut source)
    sm: _Machine,  #336 (line in Coconut source)
    body: _coconut.typing.Callable[[_Log], IO[(_coconut.typing.Tuple[T.Any,  #337 (line in Coconut source)
    T.Any])]]) -> IO[(_coconut.typing.Tuple[History[T.Any, T.Any],  #338 (line in Coconut source)
    (_coconut.typing.Tuple[T.Any,  #337 (line in Coconut source)
    T.Any])])]:  #338 (line in Coconut source)
    """What body gives, whose first part is a model, after cleaning up, also if it's interrupted."""  #339 (line in Coconut source)
    log = await newLog  #340 (line in Coconut source)
    found = await mask(lambda restore: _then(  #341 (line in Coconut source)
        (onException)(restore(body(log)), getLog(log).__bind__(  #342 (line in Coconut source)
            _coconut_base_compose(_coconut_partial(mkModel, sm), (sm.cleanup, 0, False)))), _coconut_base_compose(_coconut.operator.itemgetter((0)),  #343 (line in Coconut source)
        (sm.cleanup, 0, False))))  #345 (line in Coconut source)
    return getLog(log).__fmap__(lambda hist: (hist, found))  #347 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def _then(action: IO[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]) -> IO[_coconut_typevar_A_0]:  #350 (line in Coconut source)
    """An action's result, once func has done something with it."""  #351 (line in Coconut source)
    return _coconut_tail_call_of(action.__bind__)(lambda x: func(x).__fmap__(const(x)))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #350 (line in Coconut source)


class _coconut_union_Check(_coconut.union_base):  #355 (line in Coconut source)
    """
    data Check = CheckPrecondition | CheckEverything | CheckNothing
    """  #358 (line in Coconut source)
    __slots__ = ()  #355 (line in Coconut source)
    if TYPE_CHECKING:  #355 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CheckEverything], _coconut.typing.Type[CheckNothing]], ...]]'  #355 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Check]]'  #355 (line in Coconut source)
    else:  #355 (line in Coconut source)
        _coconut_union_variants = ('CheckEverything', 'CheckNothing')  #355 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Check = _coconut.class_named(_coconut_py_str('Check'))(_coconut_union_Check)  #355 (line in Coconut source)
class CheckEverything(_coconut_union_Check, _coconut.collections.namedtuple("CheckEverything", ()), _coconut.union_variant):  #359 (line in Coconut source)
    __slots__ = ()  #359 (line in Coconut source)
    _coconut_is_data = True  #359 (line in Coconut source)
    __match_args__ = ()  #359 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #359 (line in Coconut source)
    def __eq__(self, other):  #359 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #359 (line in Coconut source)
    def __hash__(self):  #359 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #359 (line in Coconut source)
    if not TYPE_CHECKING:  #359 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #359 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #359 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #359 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #359 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #359 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #359 (line in Coconut source)

class CheckNothing(_coconut_union_Check, _coconut.collections.namedtuple("CheckNothing", ()), _coconut.union_variant):  #360 (line in Coconut source)
    __slots__ = ()  #360 (line in Coconut source)
    _coconut_is_data = True  #360 (line in Coconut source)
    __match_args__ = ()  #360 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #360 (line in Coconut source)
    def __eq__(self, other):  #360 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #360 (line in Coconut source)
    def __hash__(self):  #360 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #360 (line in Coconut source)
    if not TYPE_CHECKING:  #360 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #360 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #360 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #360 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #360 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #360 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #360 (line in Coconut source)



if TYPE_CHECKING:  #355 (line in Coconut source)
    Check: _coconut.typing.TypeAlias = CheckEverything | CheckNothing  #355 (line in Coconut source)
else:  #355 (line in Coconut source)
    _coconut_union_Check.__union_variants__ = (CheckEverything, CheckNothing)  #355 (line in Coconut source)
    _coconut_union_Check.__union__ = _coconut_union_Check  #355 (line in Coconut source)
    Check = _coconut_union_Check  #355 (line in Coconut source)

class ExecutionState(_coconut.NamedTuple("ExecutionState", [("environment", 'Environment'), ("symbolicModel", 'T.Any'), ("counter", 'Counter'), ("concreteModel", 'T.Any')])):  #363 (line in Coconut source)
    """What running commands goes on from: Haskell's (Environment, model Symbolic, Counter, model Concrete)."""  #369 (line in Coconut source)


    __slots__ = ()  #363 (line in Coconut source)
    _coconut_is_data = True  #363 (line in Coconut source)
    __match_args__ = ('environment', 'symbolicModel', 'counter', 'concreteModel')  #363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #363 (line in Coconut source)
    def __eq__(self, other):  #363 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #363 (line in Coconut source)
    def __hash__(self):  #363 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #363 (line in Coconut source)
    if not TYPE_CHECKING:  #363 (line in Coconut source)
        environment: Environment  #363 (line in Coconut source)
        symbolicModel: T.Any  #363 (line in Coconut source)
        counter: Counter  #363 (line in Coconut source)
        concreteModel: T.Any  #363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #363 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (environment, symbolicModel, counter, concreteModel,) = _coconut.data_field_getters(4)  #363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #363 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('environment', 'symbolicModel', 'counter', 'concreteModel'))  #363 (line in Coconut source)

def startingState(sm: _Machine) -> ExecutionState:  #372 (line in Coconut source)
    """The state before any commands."""  #373 (line in Coconut source)
    return ExecutionState(frozendict(), sm.initModel, newCounter, sm.initModel)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startingState)  #372 (line in Coconut source)


@do  #377 (line in Coconut source)
@_coconut_lazy_annotated  #378 (line in Coconut source)
async def executeCommands(  #378 (line in Coconut source)
    sm: _Machine,  #379 (line in Coconut source)
    log: _Log,  #380 (line in Coconut source)
    pid: Pid,  #381 (line in Coconut source)
    check: Check,  #382 (line in Coconut source)
    cmds: _Commands,  #383 (line in Coconut source)
    state: ExecutionState  #384 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Reason, ExecutionState])]:  #385 (line in Coconut source)
    """
    executeCommands ::
        StateMachine model cmd m resp -> TChan (Pid, HistoryEvent cmd resp) -> Pid -> Check
            -> Commands cmd resp
            -> StateT (Environment, model Symbolic, Counter, model Concrete) m Reason
    -- runs commands in one thread. The models are only kept up to date if everything is checked,
    -- since other threads change what they're of otherwise
    """  #393 (line in Coconut source)
    if not cmds.unCommands:  #394 (line in Coconut source)
        return pure((Ok(), state))  #395 (line in Coconut source)
    first, *rest = cmds.unCommands  #396 (line in Coconut source)
    checking = check == CheckEverything()  #397 (line in Coconut source)
    allowed = _reason(  #398 (line in Coconut source)
        PreconditionFailed,  #399 (line in Coconut source)
        sm.precondition(state.symbolicModel, first.command) if checking else True)  #400 (line in Coconut source)
    if allowed != Ok():  #402 (line in Coconut source)
        return pure((allowed, state))  #403 (line in Coconut source)
    cmd = either(  #404 (line in Coconut source)
        lambda missing: error(f"executeCommands: {show(missing)}"),  #405 (line in Coconut source)
        ident,  #406 (line in Coconut source)
        reify(state.environment, first.command))  #407 (line in Coconut source)
    await _logged(log, pid, Invocation(cmd, first.vars_))  #409 (line in Coconut source)
    given = await tryAny(pure(cmd).__bind__(sm.semantics))  #410 (line in Coconut source)
    return _went_on(sm, log, pid, check, Commands(rest), state, first, cmd, given)  #411 (line in Coconut source)



if TYPE_CHECKING:  #414 (line in Coconut source)
    @_coconut_tco  #414 (line in Coconut source)
    def _went_on(sm: _Machine, log: _Log, pid: Pid, check: Check, rest: _Commands, state: ExecutionState, c: Command[T.Any, T.Any], cmd: T.Any, given: Either[T.Any, T.Any]) -> IO[(_coconut.typing.Tuple[Reason, ExecutionState])]:  #414 (line in Coconut source)
        """What comes after a command, from what it gave or raised."""  #414 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #414 (line in Coconut source)
            if _coconut.isinstance(given, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(given, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #414 (line in Coconut source)
                pass  #414 (line in Coconut source)
            else:  #414 (line in Coconut source)
                _coconut.match_must_be_total(given)  #414 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #427 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #432 (line in Coconut source)
        if _coconut.isinstance(given, Left):  #427 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(given))[0]  #427 (line in Coconut source)
            _coconut_case_problem_0 = displayException(exc)  #428 (line in Coconut source)
            return _logged(log, pid, Exception(_coconut_case_problem_0)).__fmap__(  #429 (line in Coconut source)
                const((ExceptionThrown(_coconut_case_problem_0), state)))  #430 (line in Coconut source)
        if _coconut.isinstance(given, Right):  #432 (line in Coconut source)
            resp = _coconut.data_fields_tuple(_coconut.fields_of(Right)(given))[0]  #432 (line in Coconut source)
            checking = check == CheckEverything()  #433 (line in Coconut source)
            _coconut_case_problem_1 = _checked(sm, checking, state, c, cmd, resp)  #434 (line in Coconut source)
            return (seqM)(_logged(log, pid, Response(resp)), (  #435 (line in Coconut source)
                executeCommands(  #436 (line in Coconut source)
                    sm, log, pid, check, rest, _gone_on(sm, checking, state, c, cmd, resp))  #437 (line in Coconut source)
                if _coconut_case_problem_1 == Ok() else pure((_coconut_case_problem_1, state))))  #439 (line in Coconut source)


        raise _coconut.NotImplementedError  #414 (line in Coconut source)
else:  #414 (line in Coconut source)
    @_coconut_tco  #414 (line in Coconut source)
    @_coconut_match_params('9 sm, log, pid, check, rest, state, c, cmd, given', {"sm": '_Machine', "log": '_Log', "pid": 'Pid', "check": 'Check', "rest": '_Commands', "state": 'ExecutionState', "c": 'Command[T.Any, T.Any]', "cmd": 'T.Any', "given": 'Either[T.Any, T.Any]', "return": 'IO[(_coconut.typing.Tuple[Reason, ExecutionState])]'})  #414 (line in Coconut source)
    def _went_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #414 (line in Coconut source)
        """What comes after a command, from what it gave or raised."""  #414 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #414 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #414 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #414 (line in Coconut source)
        if not _coconut_match_check_0:  #427 (line in Coconut source)
            if _coconut_match_args_len == 9 and not _coconut_match_kwargs or (_coconut_match_args_len == 9) and ("log" not in _coconut_match_kwargs) and ("pid" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #427 (line in Coconut source)
                _coconut_match_set_name_log = _coconut_match_args[1]  #427 (line in Coconut source)
                _coconut_match_set_name_pid = _coconut_match_args[2]  #427 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[5]  #427 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[8]  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #427 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #427 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #427 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_4[0]  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_0 = True  #427 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #427 (line in Coconut source)
                        _coconut_match_check_0 = None  #427 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Left, 'Left', 1, ())  #427 (line in Coconut source)
            if _coconut_match_check_0:  #427 (line in Coconut source)
                log = _coconut_match_set_name_log  #427 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #427 (line in Coconut source)
                state = _coconut_match_set_name_state  #427 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #427 (line in Coconut source)

                problem = displayException(exc)  #428 (line in Coconut source)
                return _coconut_tail_call_of(_logged(log, pid, Exception(problem)).__fmap__)(  #429 (line in Coconut source)
                    const((ExceptionThrown(problem), state)))  #430 (line in Coconut source)

        if not _coconut_match_check_0:  #432 (line in Coconut source)
            if _coconut_match_args_len == 9 and not _coconut_match_kwargs or (_coconut_match_args_len == 9) and ("sm" not in _coconut_match_kwargs) and ("log" not in _coconut_match_kwargs) and ("pid" not in _coconut_match_kwargs) and ("check" not in _coconut_match_kwargs) and ("rest" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ("c" not in _coconut_match_kwargs) and ("cmd" not in _coconut_match_kwargs):  #432 (line in Coconut source)
                _coconut_match_set_name_sm = _coconut_match_args[0]  #432 (line in Coconut source)
                _coconut_match_set_name_log = _coconut_match_args[1]  #432 (line in Coconut source)
                _coconut_match_set_name_pid = _coconut_match_args[2]  #432 (line in Coconut source)
                _coconut_match_set_name_check = _coconut_match_args[3]  #432 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_args[4]  #432 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[5]  #432 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_args[6]  #432 (line in Coconut source)
                _coconut_match_set_name_cmd = _coconut_match_args[7]  #432 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[8]  #432 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #432 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #432 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #432 (line in Coconut source)
                        _coconut_match_set_name_resp = _coconut_match_temp_6[0]  #432 (line in Coconut source)
                        if not _coconut_match_kwargs:  #432 (line in Coconut source)
                            _coconut_match_check_0 = True  #432 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #432 (line in Coconut source)
                        _coconut_match_check_0 = None  #432 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Right, 'Right', 1, ())  #432 (line in Coconut source)
            if _coconut_match_check_0:  #432 (line in Coconut source)
                sm = _coconut_match_set_name_sm  #432 (line in Coconut source)
                log = _coconut_match_set_name_log  #432 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #432 (line in Coconut source)
                check = _coconut_match_set_name_check  #432 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #432 (line in Coconut source)
                state = _coconut_match_set_name_state  #432 (line in Coconut source)
                c = _coconut_match_set_name_c  #432 (line in Coconut source)
                cmd = _coconut_match_set_name_cmd  #432 (line in Coconut source)
                resp = _coconut_match_set_name_resp  #432 (line in Coconut source)

                checking = check == CheckEverything()  #433 (line in Coconut source)
                problem = _checked(sm, checking, state, c, cmd, resp)  #434 (line in Coconut source)
                return _coconut_tail_call_of((seqM))(_logged(log, pid, Response(resp)), (  #435 (line in Coconut source)
                    executeCommands(  #436 (line in Coconut source)
                        sm, log, pid, check, rest, _gone_on(sm, checking, state, c, cmd, resp))  #437 (line in Coconut source)
                    if problem == Ok() else pure((problem, state))))  #439 (line in Coconut source)



        if not _coconut_match_check_0:  #414 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _went_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #414 (line in Coconut source)




def _values(resp: T.Any) -> T.List[T.Any]:  #443 (line in Coconut source)
    return [r.ref.concreteValue for r in references(resp)]  # type: ignore  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #443 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def _checked(  #447 (line in Coconut source)
    sm: _Machine,  #448 (line in Coconut source)
    checking: bool,  #449 (line in Coconut source)
    state: ExecutionState,  #450 (line in Coconut source)
    c: Command[T.Any, T.Any],  #451 (line in Coconut source)
    cmd: T.Any,  #452 (line in Coconut source)
    resp: T.Any  #453 (line in Coconut source)
    ) -> Reason:  #454 (line in Coconut source)
    """What's wrong with what a command gave, or Ok()."""  #455 (line in Coconut source)
    if len(c.vars_) != len(_values(resp)):  #456 (line in Coconut source)
        return _coconut_tail_call_of(MockSemanticsMismatch)(_mismatch(cmd, c.vars_, resp))  #457 (line in Coconut source)
    if not checking:  #458 (line in Coconut source)
        return _coconut_tail_call_of(Ok)()  #459 (line in Coconut source)
    after = _reason(  #460 (line in Coconut source)
        PostconditionFailed, sm.postcondition(state.concreteModel, cmd, resp))  #461 (line in Coconut source)
    if after != Ok() or sm.invariant is None:  #463 (line in Coconut source)
        return after  #463 (line in Coconut source)
    return _coconut_tail_call_of(_reason)(  #463 (line in Coconut source)
        InvariantBroken, sm.invariant(state.concreteModel))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #447 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def _reason(  #468 (line in Coconut source)
    failed: _coconut.typing.Callable[[str], Reason],  #469 (line in Coconut source)
    condition: _coconut.typing.Union[Logic, bool]  #470 (line in Coconut source)
    ) -> Reason:  #471 (line in Coconut source)
    _coconut_case_match_to_0 = logic(condition)  #471 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #472 (line in Coconut source)
    if TYPE_CHECKING:  #472 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #472 (line in Coconut source)
        _coconut_match_set_name_ce = _coconut.unmatched  #472 (line in Coconut source)
        ce = _coconut.unmatched  #472 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, VFalse if TYPE_CHECKING or _coconut_type(VFalse) is _coconut_type else _coconut_checkable(VFalse)):  #472 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, VFalse, 'VFalse', 1)  # type: _coconut_matched_fields  #472 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #472 (line in Coconut source)
            _coconut_match_set_name_ce = _coconut_match_temp_7[0]  #472 (line in Coconut source)
            _coconut_case_match_check_0 = True  #472 (line in Coconut source)
    if _coconut_case_match_check_0:  #472 (line in Coconut source)
        ce = _coconut_match_set_name_ce  #472 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #472 (line in Coconut source)
        return _coconut_tail_call_of(failed)(show(ce))  #472 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #473 (line in Coconut source)
        if TYPE_CHECKING:  #473 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #473 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, VTrue if TYPE_CHECKING or _coconut_type(VTrue) is _coconut_type else _coconut_checkable(VTrue)):  #473 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, VTrue, 'VTrue', 0)  # type: _coconut_matched_fields  #473 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #473 (line in Coconut source)
                _coconut_case_match_check_0 = True  #473 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #473 (line in Coconut source)
            return _coconut_tail_call_of(Ok)()  #473 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #468 (line in Coconut source)
        if TYPE_CHECKING:  #468 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #468 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(VFalse, 1)[0] or VFalse) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(VTrue, 0)[0] or VTrue):  #468 (line in Coconut source)
                _coconut.match_already_handled()  #468 (line in Coconut source)
            else:  #468 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #468 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #468 (line in Coconut source)

    raise _coconut_MatchError('def _reason(failed: str -> Reason, condition: Logic | bool) -> Reason = match logic(condition):', _coconut_case_match_to_0)  #468 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reason)  #468 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def _gone_on(  #476 (line in Coconut source)
    sm: _Machine,  #477 (line in Coconut source)
    checking: bool,  #478 (line in Coconut source)
    state: ExecutionState,  #479 (line in Coconut source)
    c: Command[T.Any, T.Any],  #480 (line in Coconut source)
    cmd: T.Any,  #481 (line in Coconut source)
    resp: T.Any  #482 (line in Coconut source)
    ) -> ExecutionState:  #483 (line in Coconut source)
    env = frozendict({**state.environment, **dict(zip(c.vars_, _values(resp)))})  #484 (line in Coconut source)
    if not checking:  #485 (line in Coconut source)
        return _coconut_tail_call_of(state._replace)(environment=env)  #486 (line in Coconut source)
    mocked, counter = runGenSym(sm.mock(state.symbolicModel, c.command), state.counter)  #487 (line in Coconut source)
    return ExecutionState(  #488 (line in Coconut source)
        env,  #489 (line in Coconut source)
        sm.transition(state.symbolicModel, c.command, mocked),  #490 (line in Coconut source)
        counter,  #491 (line in Coconut source)
        sm.transition(state.concreteModel, cmd, resp))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gone_on)  #476 (line in Coconut source)


def _mismatch(cmd: T.Any, names: _coconut.typing.Sequence[Var], resp: T.Any) -> str:  #518 (line in Coconut source)
    return f"""
Mismatch between `mock` and `semantics`.

The definition of `mock` for the command:

{_indented(cmd)}

returns the following references:

{_indented(list(names))}

while the response from `semantics`:

{_indented(resp)}

returns the following references:

{_indented([type(x).__name__ for x in _values(resp)])}

Continuing to execute commands at this point could result in scope
errors, because we might have commands that use references (returned
by `mock`) that are not available (returned by `semantics`).
"""  #518 (line in Coconut source)


# Showing what happened:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #518 (line in Coconut source)


def showHistory(  #524 (line in Coconut source)
    sm: _Machine,  #525 (line in Coconut source)
    hist: History[T.Any, T.Any],  #526 (line in Coconut source)
    tags: _coconut.typing.Optional[_coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]]=None  #527 (line in Coconut source)
    ) -> str:  #528 (line in Coconut source)
    """What prettyPrintHistory prints."""  #529 (line in Coconut source)
    _coconut_where_ops_0 = makeOperations(hist.unHistory)  #541 (line in Coconut source)
    _coconut_where_finished_0 = not (_coconut_where_ops_0 and (isinstance)(_coconut_where_ops_0[-1], Crash))  #542 (line in Coconut source)
    _coconut_where_models_0 = (list)(scan(  #543 (line in Coconut source)
        lambda model, op: sm.transition(model, op.command, op.response),  #544 (line in Coconut source)
        [op for op in _coconut_where_ops_0 if (isinstance)(op, Done)],  #545 (line in Coconut source)
        sm.initModel))  #546 (line in Coconut source)
    _coconut_where_noted_0 = windowsof(2, [[], *(([[] for _ in _coconut_where_ops_0] if tags is None else tags))])  #548 (line in Coconut source)


    return "".join([  #530 (line in Coconut source)
        "\n", *(  #531 (line in Coconut source)
            f"{_difference(before, model)}\n\n   == {_shown_operation(op)} [ {op.thread.unPid} ]\n"  #533 (line in Coconut source)
            + _tagged(old, new) + "\n"  #534 (line in Coconut source)
            for (before, model), op, (old, new) in zip(  #535 (line in Coconut source)
                windowsof(2, [_coconut_where_models_0[0], *_coconut_where_models_0]), _coconut_where_ops_0, _coconut_where_noted_0)),  #536 (line in Coconut source)
        *([_difference(*[_coconut_where_models_0[0], *_coconut_where_models_0][-2:]) + "\n\n",] if _coconut_where_finished_0 else [])])  #539 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showHistory)  #524 (line in Coconut source)


if TYPE_CHECKING:  #551 (line in Coconut source)
    def _shown_operation(op: Operation[T.Any, T.Any]) -> str:  #551 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #551 (line in Coconut source)
            if _coconut.isinstance(op, _coconut.unhandled_data_type(Crash, 3)[0] or Crash) or _coconut.isinstance(op, _coconut.unhandled_data_type(Done, 3)[0] or Done):  #551 (line in Coconut source)
                pass  #551 (line in Coconut source)
            else:  #551 (line in Coconut source)
                _coconut.match_must_be_total(op)  #551 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Crash, 'Crash', 3)  # type: _coconut_matched_fields  #553 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Done, 'Done', 3)  # type: _coconut_matched_fields  #554 (line in Coconut source)
        if _coconut.isinstance(op, Crash):  #553 (line in Coconut source)
            _coconut_case_cmd_0 = _coconut.data_fields_tuple(_coconut.fields_of(Crash)(op))[0]  #553 (line in Coconut source)
            problem = _coconut.data_fields_tuple(_coconut.fields_of(Crash)(op))[1]  #553 (line in Coconut source)
            return f"{ppShow(_coconut_case_cmd_0)} ==> {problem}"  #553 (line in Coconut source)
        if _coconut.isinstance(op, Done):  #554 (line in Coconut source)
            _coconut_case_cmd_1 = _coconut.data_fields_tuple(_coconut.fields_of(Done)(op))[0]  #554 (line in Coconut source)
            resp = _coconut.data_fields_tuple(_coconut.fields_of(Done)(op))[1]  #554 (line in Coconut source)
            return f"{ppShow(_coconut_case_cmd_1)} ==> {ppShow(resp)}"  #554 (line in Coconut source)


        raise _coconut.NotImplementedError  #551 (line in Coconut source)
else:  #551 (line in Coconut source)
    @_coconut_match_params('1 op', {"op": 'Operation[T.Any, T.Any]', "return": 'str'})  #551 (line in Coconut source)
    def _shown_operation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #551 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #551 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #551 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #551 (line in Coconut source)
        if not _coconut_match_check_1:  #553 (line in Coconut source)
            if _coconut_match_args_len == 1:  #553 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #553 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Crash if TYPE_CHECKING or _coconut_type(Crash) is _coconut_type else _coconut_checkable(Crash)):  #553 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Crash, 'Crash', 3)  # type: _coconut_matched_fields  #553 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #553 (line in Coconut source)
                        _coconut_match_set_name_cmd = _coconut_match_temp_10[0]  #553 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_10[1]  #553 (line in Coconut source)
                        if not _coconut_match_kwargs:  #553 (line in Coconut source)
                            _coconut_match_check_1 = True  #553 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #553 (line in Coconut source)
                        _coconut_match_check_1 = None  #553 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, Crash, 'Crash', 3, ())  #553 (line in Coconut source)
            if _coconut_match_check_1:  #553 (line in Coconut source)
                cmd = _coconut_match_set_name_cmd  #553 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #553 (line in Coconut source)

                return f"{ppShow(cmd)} ==> {problem}"  #553 (line in Coconut source)

        if not _coconut_match_check_1:  #554 (line in Coconut source)
            if _coconut_match_args_len == 1:  #554 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #554 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #554 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Done, 'Done', 3)  # type: _coconut_matched_fields  #554 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #554 (line in Coconut source)
                        _coconut_match_set_name_cmd = _coconut_match_temp_12[0]  #554 (line in Coconut source)
                        _coconut_match_set_name_resp = _coconut_match_temp_12[1]  #554 (line in Coconut source)
                        if not _coconut_match_kwargs:  #554 (line in Coconut source)
                            _coconut_match_check_1 = True  #554 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #554 (line in Coconut source)
                        _coconut_match_check_1 = None  #554 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Done, 'Done', 3, ())  #554 (line in Coconut source)
            if _coconut_match_check_1:  #554 (line in Coconut source)
                cmd = _coconut_match_set_name_cmd  #554 (line in Coconut source)
                resp = _coconut_match_set_name_resp  #554 (line in Coconut source)

                return f"{ppShow(cmd)} ==> {ppShow(resp)}"  #554 (line in Coconut source)



        if not _coconut_match_check_1:  #551 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_operation', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #551 (line in Coconut source)




def _tagged(old: _coconut.typing.Sequence[T.Any], new: _coconut.typing.Sequence[T.Any]) -> str:  #557 (line in Coconut source)
    return "\n   " + _difference(list(old), list(new)) + "\n" if new else ""  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tagged)  #557 (line in Coconut source)


def _difference(before: T.Any, after: T.Any) -> str:  #561 (line in Coconut source)
    """What a value looks like, with a - before what isn't there any more, and a + before what's new."""  #562 (line in Coconut source)
    return "\n".join(  #563 (line in Coconut source)
        [_marked(change)  #564 (line in Coconut source)
        for change in getDiff(ppShow(before).splitlines(), ppShow(after).splitlines())])  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_difference)  #561 (line in Coconut source)


if TYPE_CHECKING:  #569 (line in Coconut source)
    def _marked(change: T.Any) -> str:  #569 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #569 (line in Coconut source)
            if _coconut.isinstance(change, _coconut.unhandled_data_type(First, 1)[0] or First) or _coconut.isinstance(change, _coconut.unhandled_data_type(Second, 1)[0] or Second) or _coconut.isinstance(change, _coconut.unhandled_data_type(Both, 2)[0] or Both):  #569 (line in Coconut source)
                pass  #569 (line in Coconut source)
            else:  #569 (line in Coconut source)
                _coconut.match_must_be_total(change)  #569 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, First, 'First', 1)  # type: _coconut_matched_fields  #571 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Second, 'Second', 1)  # type: _coconut_matched_fields  #572 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Both, 'Both', 2)  # type: _coconut_matched_fields  #573 (line in Coconut source)
        if _coconut.isinstance(change, First):  #571 (line in Coconut source)
            _coconut_case_line_0 = _coconut.data_fields_tuple(_coconut.fields_of(First)(change))[0]  #571 (line in Coconut source)
            return "-" + _coconut_case_line_0  #571 (line in Coconut source)
        if _coconut.isinstance(change, Second):  #572 (line in Coconut source)
            _coconut_case_line_1 = _coconut.data_fields_tuple(_coconut.fields_of(Second)(change))[0]  #572 (line in Coconut source)
            return "+" + _coconut_case_line_1  #572 (line in Coconut source)
        if _coconut.isinstance(change, Both):  #573 (line in Coconut source)
            _coconut_case_line_2 = _coconut.data_fields_tuple(_coconut.fields_of(Both)(change))[0]  #573 (line in Coconut source)
            return _coconut_case_line_2  #573 (line in Coconut source)


        raise _coconut.NotImplementedError  #569 (line in Coconut source)
else:  #569 (line in Coconut source)
    @_coconut_match_params('1 change', {"change": 'T.Any', "return": 'str'})  #569 (line in Coconut source)
    def _marked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #569 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #569 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #569 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #569 (line in Coconut source)
        if not _coconut_match_check_2:  #571 (line in Coconut source)
            if _coconut_match_args_len == 1:  #571 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #571 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, First if TYPE_CHECKING or _coconut_type(First) is _coconut_type else _coconut_checkable(First)):  #571 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, First, 'First', 1)  # type: _coconut_matched_fields  #571 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #571 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_14[0]  #571 (line in Coconut source)
                        if not _coconut_match_kwargs:  #571 (line in Coconut source)
                            _coconut_match_check_2 = True  #571 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #571 (line in Coconut source)
                        _coconut_match_check_2 = None  #571 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, First, 'First', 1, ())  #571 (line in Coconut source)
            if _coconut_match_check_2:  #571 (line in Coconut source)
                line = _coconut_match_set_name_line  #571 (line in Coconut source)

                return "-" + line  #571 (line in Coconut source)

        if not _coconut_match_check_2:  #572 (line in Coconut source)
            if _coconut_match_args_len == 1:  #572 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #572 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Second if TYPE_CHECKING or _coconut_type(Second) is _coconut_type else _coconut_checkable(Second)):  #572 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Second, 'Second', 1)  # type: _coconut_matched_fields  #572 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #572 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_16[0]  #572 (line in Coconut source)
                        if not _coconut_match_kwargs:  #572 (line in Coconut source)
                            _coconut_match_check_2 = True  #572 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #572 (line in Coconut source)
                        _coconut_match_check_2 = None  #572 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_15, Second, 'Second', 1, ())  #572 (line in Coconut source)
            if _coconut_match_check_2:  #572 (line in Coconut source)
                line = _coconut_match_set_name_line  #572 (line in Coconut source)

                return "+" + line  #572 (line in Coconut source)

        if not _coconut_match_check_2:  #573 (line in Coconut source)
            if _coconut_match_args_len == 1:  #573 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #573 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Both if TYPE_CHECKING or _coconut_type(Both) is _coconut_type else _coconut_checkable(Both)):  #573 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Both, 'Both', 2)  # type: _coconut_matched_fields  #573 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #573 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_18[0]  #573 (line in Coconut source)
                        if not _coconut_match_kwargs:  #573 (line in Coconut source)
                            _coconut_match_check_2 = True  #573 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #573 (line in Coconut source)
                        _coconut_match_check_2 = None  #573 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_17, Both, 'Both', 2, ())  #573 (line in Coconut source)
            if _coconut_match_check_2:  #573 (line in Coconut source)
                line = _coconut_match_set_name_line  #573 (line in Coconut source)

                return line  #573 (line in Coconut source)



        if not _coconut_match_check_2:  #569 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _marked', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #569 (line in Coconut source)




@_coconut_tco  #576 (line in Coconut source)
def putLazily(text: _coconut.typing.Callable[[], str]) -> IO[Unit]:  #576 (line in Coconut source)
    """Prints a text that takes a while to make, and is only made if it's printed."""  #577 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: write_report(text()))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putLazily)  #576 (line in Coconut source)


@_coconut_tco  #581 (line in Coconut source)
def prettyPrintHistory(sm: _Machine, hist: History[T.Any, T.Any]) -> IO[Unit]:  #581 (line in Coconut source)
    """
    prettyPrintHistory :: StateMachine model cmd m resp -> History cmd resp -> IO ()
    -- the commands, what they gave, and how the model changed
    """  #585 (line in Coconut source)
    return _coconut_tail_call_of(putLazily)(lambda: showHistory(sm, hist))  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyPrintHistory)  #581 (line in Coconut source)


@_coconut_tco  #589 (line in Coconut source)
def prettyCommands(  #589 (line in Coconut source)
    sm: _Machine,  #590 (line in Coconut source)
    hist: History[T.Any, T.Any],  #591 (line in Coconut source)
    prop: T.Any  #592 (line in Coconut source)
    ) -> PropertyM[Unit]:  #593 (line in Coconut source)
    """
    prettyCommands ::
        StateMachine model cmd m resp -> History cmd resp -> Property -> PropertyM m ()
    -- a property, with prettyPrintHistory for when it doesn't hold
    """  #598 (line in Coconut source)
    return _coconut_tail_call_of((whenFailM))(prettyPrintHistory(sm, hist), prop)  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyCommands)  #589 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def prettyPrintHistory_(  #602 (line in Coconut source)
    sm: _Machine,  #603 (line in Coconut source)
    tag: _coconut.typing.Callable[[T.List[Event[T.Any, T.Any, T.Any]]], _coconut.typing.Sequence[T.Any]],  #604 (line in Coconut source)
    cmds: _Commands,  #605 (line in Coconut source)
    hist: History[T.Any, T.Any]  #606 (line in Coconut source)
    ) -> IO[Unit]:  #607 (line in Coconut source)
    """
    prettyPrintHistory' ::
        StateMachine model cmd m resp -> ([Event model cmd resp Symbolic] -> [tag])
            -> Commands cmd resp -> History cmd resp -> IO ()
    -- also with the tags of the commands up to each one
    """  #613 (line in Coconut source)
    return _coconut_tail_call_of(putLazily)(lambda: showHistory(sm, hist, _all_tags(tag, execCmds(sm, cmds))))  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyPrintHistory_)  #602 (line in Coconut source)


def _all_tags(tag: T.Any, events: T.List[T.Any]) -> T.List[T.Any]:  #617 (line in Coconut source)
    """The tags of the first event, of the first two, and so on."""  #618 (line in Coconut source)
    return [tag(events[:i + 1]) for i in range(len(events))]  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_tags)  #617 (line in Coconut source)


@_coconut_tco  #622 (line in Coconut source)
def prettyCommands_(  #622 (line in Coconut source)
    sm: _Machine,  #623 (line in Coconut source)
    tag: _coconut.typing.Callable[[T.List[Event[T.Any, T.Any, T.Any]]], _coconut.typing.Sequence[T.Any]],  #624 (line in Coconut source)
    cmds: _Commands,  #625 (line in Coconut source)
    hist: History[T.Any, T.Any],  #626 (line in Coconut source)
    prop: T.Any  #627 (line in Coconut source)
    ) -> PropertyM[Unit]:  #628 (line in Coconut source)
    """
    prettyCommands' ::
        StateMachine model cmd m resp -> ([Event model cmd resp Symbolic] -> [tag])
            -> Commands cmd resp -> History cmd resp -> Property -> PropertyM m ()
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of((whenFailM))(prettyPrintHistory_(sm, tag, cmds, hist), prop)  #634 (line in Coconut source)


# Keeping counterexamples:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyCommands_)  #622 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def saveCommands(folder: str, cmds: _Commands, prop: T.Any) -> Property:  #640 (line in Coconut source)
    """
    saveCommands :: FilePath -> Commands cmd resp -> Property -> Property
    -- writes the commands into a file named after the time, if the property doesn't hold
    """  #644 (line in Coconut source)
    return _coconut_tail_call_of(whenFail)(_saved(folder, cmds), prop)  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveCommands)  #640 (line in Coconut source)


@do  #648 (line in Coconut source)
@_coconut_lazy_annotated  #649 (line in Coconut source)
async def _saved(folder: str, cmds: _Commands) -> IO[Unit]:  #649 (line in Coconut source)
    await createDirectoryIfMissing(True, folder)  #650 (line in Coconut source)
    now = await getZonedTime  #651 (line in Coconut source)
    # (Haskell's names have colons, which Windows doesn't allow)
    path = (_coconut_op_U3c_U2f_U3e)(folder, formatTime(defaultTimeLocale, "%Y-%m-%d_%H-%M-%S", now))  #653 (line in Coconut source)
    await writeFile(path, ppShow(cmds))  #654 (line in Coconut source)
    return putStrLn(f"Saved counterexample in: {path}\n")  #655 (line in Coconut source)



@do  #658 (line in Coconut source)
@_coconut_lazy_annotated  #659 (line in Coconut source)
async def runSavedCommands(  #659 (line in Coconut source)
    sm: _Machine,  #660 (line in Coconut source)
    path: str,  #661 (line in Coconut source)
    tp: TypeForm[_Commands]=Commands  #662 (line in Coconut source)
    ) -> PropertyM[(_coconut.typing.Tuple[_Commands, History[T.Any, T.Any], T.Any, Reason])]:  #663 (line in Coconut source)
    """
    runSavedCommands ::
        StateMachine model cmd m resp -> FilePath
            -> PropertyM m (Commands cmd resp, History cmd resp, model Concrete, Reason)
    -- the types of the commands and responses have to derive Read. Give them, as in
    -- Commands[MyCommand, MyResponse], if other types have constructors with the same names
    """  #670 (line in Coconut source)
    cmds: _Commands = read(await run(readFile(path)), tp)  #671 (line in Coconut source)
    hist, model, reason = await runCommands(sm, cmds)  #672 (line in Coconut source)
    return pure((cmds, hist, model, reason))  #673 (line in Coconut source)


# Which commands there are:



@_coconut_tco  #679 (line in Coconut source)
def commandName(c: Command[T.Any, T.Any]) -> str:  #679 (line in Coconut source)
    """
    commandName :: CommandNames cmd => Command cmd resp -> String
    -- a type can define __cmdName__ and a static __cmdNames__, for names other than its constructors'
    """  #683 (line in Coconut source)
    return _coconut_tail_call_of(cmdName)(c.command)  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commandName)  #679 (line in Coconut source)


@_coconut_tco  #687 (line in Coconut source)
def cmdName(cmd: T.Any) -> str:  #687 (line in Coconut source)
    """
    class CommandNames cmd where
        cmdName :: cmd r -> String
    """  #691 (line in Coconut source)
    if (defines)(cmd, "__cmdName__"):  #692 (line in Coconut source)
        return _coconut_tail_call_of(method(cmd, "__cmdName__"))()  #692 (line in Coconut source)
    return type(cmd).__name__  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdName)  #687 (line in Coconut source)


def cmdNames(cmd: T.Any) -> T.List[str]:  #695 (line in Coconut source)
    """
    class CommandNames cmd where
        cmdNames :: Proxy (cmd r) -> [String]
    -- of the type of a command
    """  #700 (line in Coconut source)
    return list(method(cmd, "__cmdNames__")()) if (defines)(cmd, "__cmdNames__") else [  #701 (line in Coconut source)
        con.__name__ for con in constructors_of((((type(cmd) if _coconut_x is None else _coconut_x) for _coconut_x in (_union_of(type(cmd)),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: (type(cmd) if _coconut_x is None else _coconut_x))(_union_of(type(cmd)))))]  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdNames)  #695 (line in Coconut source)


def commandNamesInOrder(cmds: _Commands) -> T.List[str]:  #706 (line in Coconut source)
    """
    commandNamesInOrder :: CommandNames cmd => Commands cmd resp -> [String]
    """  #709 (line in Coconut source)
    return [commandName(c) for c in cmds.unCommands]  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commandNamesInOrder)  #706 (line in Coconut source)


def commandNames(cmds: _Commands) -> T.List[(_coconut.typing.Tuple[str, int])]:  #713 (line in Coconut source)
    """
    commandNames :: CommandNames cmd => Commands cmd resp -> [(String, Int)]
    -- how many there are of each
    """  #717 (line in Coconut source)
    return sorted(  #718 (line in Coconut source)
        mapreduce(lambda name: (name, 1), commandNamesInOrder(cmds), reduce_func=(_coconut.operator.add)).items())  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commandNames)  #713 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def checkCommandNames(cmds: _Commands, prop: T.Any) -> Property:  #723 (line in Coconut source)
    """
    checkCommandNames :: CommandNames cmd => Commands cmd resp -> Property -> Property
    -- with a table of how often each kind of command is there
    """  #727 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)("Commands", [name for name, _ in commandNames(cmds)], prop)  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCommandNames)  #723 (line in Coconut source)


@_coconut_tco  #731 (line in Coconut source)
def coverCommandNames(cmds: _Commands, prop: T.Any) -> Property:  #731 (line in Coconut source)
    """
    coverCommandNames :: CommandNames cmd => Commands cmd resp -> Property -> Property
    -- expects at least 1% of the tests to have every kind of command
    """  #735 (line in Coconut source)
    return _coconut_tail_call_of(cover)(1, coversAll(cmds.unCommands), "coverage", prop)  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverCommandNames)  #731 (line in Coconut source)


def coversAll(cmds: _coconut.typing.Sequence[Command[T.Any, T.Any]]) -> bool:  #739 (line in Coconut source)
    """Whether there's a command of every kind."""  #740 (line in Coconut source)
    return bool(cmds) and set(map(commandName, cmds)) == set(cmdNames(cmds[0].command))  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coversAll)  #739 (line in Coconut source)


@_coconut_tco  #744 (line in Coconut source)
def showLabelledExamples_(  #744 (line in Coconut source)
    sm: _Machine,  #745 (line in Coconut source)
    seed: Maybe[int],  #746 (line in Coconut source)
    tests: int,  #747 (line in Coconut source)
    tag: _coconut.typing.Callable[[T.List[Event[T.Any, T.Any, T.Any]]], _coconut.typing.Iterable[T.Any]],  #748 (line in Coconut source)
    focus: _coconut.typing.Callable[[T.Any], bool]  #749 (line in Coconut source)
    ) -> IO[Unit]:  #750 (line in Coconut source)
    """
    showLabelledExamples' ::
        StateMachine model cmd m resp -> Maybe Int -> Int
            -> ([Event model cmd resp Symbolic] -> [tag]) -> (tag -> Bool) -> IO ()
    """  #755 (line in Coconut source)
    return _coconut_tail_call_of(maybe(randomRIO((1, 999999)), pure, seed).__bind__)(_coconut_complex_partial(  #756 (line in Coconut source)
        _examples, {0: sm, 2: tests, 3: tag, 4: focus}, 5, ()))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLabelledExamples_)  #744 (line in Coconut source)


@do  #761 (line in Coconut source)
@_coconut_lazy_annotated  #762 (line in Coconut source)
async def _examples(  #762 (line in Coconut source)
    sm: _Machine,  #763 (line in Coconut source)
    seed: int,  #764 (line in Coconut source)
    tests: int,  #765 (line in Coconut source)
    tag: T.Any,  #766 (line in Coconut source)
    focus: T.Any  #767 (line in Coconut source)
    ) -> IO[Unit]:  #768 (line in Coconut source)
    await labelledExamplesWith(  #769 (line in Coconut source)
        stdArgs._replace(seed=seed, maxSuccess=tests),  #770 (line in Coconut source)
        forAllShrinkShow(generateCommands(sm), _coconut_partial(shrinkCommands, sm), ppShow, lambda cmds: (  #771 (line in Coconut source)
            collects(filter(focus, tag(execCmds(sm, cmds))), True))))  #772 (line in Coconut source)
    return putStrLn(f"Used replaySeed {seed}")  #775 (line in Coconut source)



@_coconut_tco  #778 (line in Coconut source)
def showLabelledExamples(  #778 (line in Coconut source)
    sm: _Machine,  #779 (line in Coconut source)
    tag: _coconut.typing.Callable[[T.List[Event[T.Any, T.Any, T.Any]]], _coconut.typing.Iterable[T.Any]]  #780 (line in Coconut source)
    ) -> IO[Unit]:  #781 (line in Coconut source)
    """
    showLabelledExamples ::
        StateMachine model cmd m resp -> ([Event model cmd resp Symbolic] -> [tag]) -> IO ()
    -- the smallest sequence of commands that has each tag
    """  #786 (line in Coconut source)
    return _coconut_tail_call_of(showLabelledExamples_)(sm, nothing, 1000, tag, const(True))  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLabelledExamples)  #778 (line in Coconut source)


__all__ = [  #790 (line in Coconut source)
    "forAllCommands",  #791 (line in Coconut source)
    "existsCommands",  #792 (line in Coconut source)
    "generateCommands",  #793 (line in Coconut source)
    "deadlockError",  #794 (line in Coconut source)
    "shrinkCommands",  #795 (line in Coconut source)
    "ValidateEnv",  #796 (line in Coconut source)
    "initValidateEnv",  #797 (line in Coconut source)
    "shrinkAndValidate",  #798 (line in Coconut source)
    "newLog",  #799 (line in Coconut source)
    "getLog",  #800 (line in Coconut source)
    "runCommands",  #801 (line in Coconut source)
    "runCommands_",  #802 (line in Coconut source)
    "withCleanup",  #803 (line in Coconut source)
    "Check",  #804 (line in Coconut source)
    "CheckEverything",  #805 (line in Coconut source)
    "CheckNothing",  #806 (line in Coconut source)
    "ExecutionState",  #807 (line in Coconut source)
    "startingState",  #808 (line in Coconut source)
    "executeCommands",  #809 (line in Coconut source)
    "showHistory",  #810 (line in Coconut source)
    "putLazily",  #811 (line in Coconut source)
    "prettyPrintHistory",  #812 (line in Coconut source)
    "prettyCommands",  #813 (line in Coconut source)
    "prettyPrintHistory_",  #814 (line in Coconut source)
    "prettyCommands_",  #815 (line in Coconut source)
    "saveCommands",  #816 (line in Coconut source)
    "runSavedCommands",  #817 (line in Coconut source)
    "commandName",  #818 (line in Coconut source)
    "cmdName",  #819 (line in Coconut source)
    "cmdNames",  #820 (line in Coconut source)
    "commandNamesInOrder",  #821 (line in Coconut source)
    "commandNames",  #822 (line in Coconut source)
    "checkCommandNames",  #823 (line in Coconut source)
    "coverCommandNames",  #824 (line in Coconut source)
    "coversAll",  #825 (line in Coconut source)
    "showLabelledExamples_",  #826 (line in Coconut source)
    "showLabelledExamples"]  #827 (line in Coconut source)
