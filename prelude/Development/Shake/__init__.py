#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x930369da

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Development/Shake/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake: build systems, as programs (the shake package).

A rule says how to make a file (or each file that matches a pattern), and
needs what it uses while it runs, so what it depends on doesn't have to be
known before:

    @do
    async def _tar(out: str) -> Action[Unit]:
        files = await readFileLines("result.txt")
        await need(files)
        return cmd_("tar -cf", [out], files)

    shakeArgs(shakeOptions, want(["result.tar"]) `seqM` ("*.tar" %> _tar)) |> unIO

A rule runs again only if something that it needed is different from the last
time, and what doesn't depend on each other is built at the same time
(shakeThreads=4, or -j4). Development.Shake.FilePath has functions for names of
files, Command for running commands, Util for makefiles and pruning, Config for
settings, Rule for rules about things that aren't files, and Database for
programs that build more than once. Development.Shake.Internal has:

    Monad      actions, which can wait without using a thread
    Pool       which of them to run next, on how many threads
    Core       rules, and building and checking what they're needed for
    Storage    the file that remembers earlier builds
    Run        whole builds
    History    sharing what was built (shakeShare)
    Rules      the kinds of rules
    Options, Args, Errors, Progress, Profile
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



from prelude.base.classes import liftIO  #33 (line in Coconut source)
from prelude.Development.Shake.Command import CmdLine  #36 (line in Coconut source)
from prelude.Development.Shake.Command import CmdResult  #36 (line in Coconut source)
from prelude.Development.Shake.Command import CmdTime  #36 (line in Coconut source)
from prelude.Development.Shake.Command import Exit  #36 (line in Coconut source)
from prelude.Development.Shake.Command import Process  #36 (line in Coconut source)
from prelude.Development.Shake.Command import Stderr  #36 (line in Coconut source)
from prelude.Development.Shake.Command import StderrBS  #36 (line in Coconut source)
from prelude.Development.Shake.Command import Stdout  #36 (line in Coconut source)
from prelude.Development.Shake.Command import StdoutBS  #36 (line in Coconut source)
from prelude.Development.Shake.Command import StdoutTrim  #36 (line in Coconut source)
from prelude.Development.Shake.Command import Stdouterr  #36 (line in Coconut source)
from prelude.Development.Shake.Command import StdouterrBS  #36 (line in Coconut source)
from prelude.Development.Shake.Command import addEnv  #36 (line in Coconut source)
from prelude.Development.Shake.Command import addPath  #36 (line in Coconut source)
from prelude.Development.Shake.Command import cmd  #36 (line in Coconut source)
from prelude.Development.Shake.Command import cmdIO  #36 (line in Coconut source)
from prelude.Development.Shake.Command import cmdIO_  #36 (line in Coconut source)
from prelude.Development.Shake.Command import cmd_  #36 (line in Coconut source)
from prelude.Development.Shake.Command import command  #36 (line in Coconut source)
from prelude.Development.Shake.Command import command_  #36 (line in Coconut source)
from prelude.Development.Shake.Database import shake  #58 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import actionBracket  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import actionCatch  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import actionFinally  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import actionOnException  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import actionRetry  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import batch  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import forP  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import getProgress  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import getShakeOptions  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import getVerbosity  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import newCache  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import newCacheIO  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import newResource  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import newResourceIO  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import newThrottle  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import newThrottleIO  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import orderOnlyAction  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import par  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import parallel  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import putError  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import putInfo  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import putVerbose  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import putWarn  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import quietly  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import reschedule  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import Resource  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import runAfter  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import traced  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import unsafeExtraThread  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import withResource  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import withResources  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import withVerbosity  #61 (line in Coconut source)
from prelude.Development.Shake.Internal.Args import shakeArgs  #95 (line in Coconut source)
from prelude.Development.Shake.Internal.Args import shakeArgsOptionsWith  #95 (line in Coconut source)
from prelude.Development.Shake.Internal.Args import shakeArgsWith  #95 (line in Coconut source)
from prelude.Development.Shake.Internal.Args import shakeOptDescrs  #95 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import AddEnv  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import AddPath  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import BinaryPipes  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import CloseFileHandles  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import CmdOption  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Cwd  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import EchoStderr  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import EchoStdout  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Env  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import FileStderr  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import FileStdin  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import FileStdout  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import InheritStdin  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import NoProcessGroup  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import RemEnv  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Shell  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Stdin  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import StdinBS  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Timeout  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Traced  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import UserCommand  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import WithStderr  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import WithStdout  #101 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RuleResult  #126 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #126 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import action  #126 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addHelpSuffix  #126 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addTarget  #126 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import alternatives  #126 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getShakeOptionsRules  #126 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import priority  #126 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import versioned  #126 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import withTargetDocs  #126 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import withoutActions  #126 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import withoutTargets  #126 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import addShakeExtra  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import copyFileChanged  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import copyFile_  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import getHashedShakeVersion  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import getShakeExtra  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import getShakeExtraRules  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import readFileLines  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import readFile_  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import withTempDir  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import withTempDirWithin  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import withTempFile  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import withTempFileWithin  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import writeFileChanged  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import writeFileLines  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Derived import writeFile_  #140 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import ShakeException  #157 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import FilePattern  #160 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import filePattern  #160 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import _coconut_op_U3c_U2f_U2f_U3e  #160 (line in Coconut source)
from prelude.Development.Shake.Internal.FilePattern import _coconut_op_U3f_U3d_U3d  #160 (line in Coconut source)
from prelude.Development.Shake.Internal.History import historyDisable  #166 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #169 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #169 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Change  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeDigest  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtime  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeAndDigest  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeAndDigestInput  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ChangeModtimeOrDigest  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Diagnostic  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Error  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Info  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Lint  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import LintBasic  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Progress  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Rebuild  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildLater  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildNormal  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildNow  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Silent  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbosity  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Warn  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import shakeOptions  #173 (line in Coconut source)
from prelude.Development.Shake.Internal.Progress import progressDisplay  #197 (line in Coconut source)
from prelude.Development.Shake.Internal.Progress import progressSimple  #197 (line in Coconut source)
from prelude.Development.Shake.Internal.Progress import progressTitlebar  #197 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import doesDirectoryExist  #202 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import doesFileExist  #202 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import getDirectoryContents  #202 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import getDirectoryDirs  #202 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import getDirectoryFiles  #202 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import getDirectoryFilesIO  #202 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import getEnv  #202 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import getEnvError  #202 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import getEnvWithDefault  #202 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import removeFiles  #202 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Directory import removeFilesAfter  #202 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import need  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import needHasChanged  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import needed  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import phony  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import phonys  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import produces  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import resultHasChanged  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import trackAllow  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import trackRead  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import trackWrite  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import want  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import _coconut_op_U25_U3e  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import _coconut_op_U3f_U3e  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import _coconut_op_U7c_U25_U3e  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import _coconut_op_U7e_U3e  #215 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Files import _coconut_op_U26_U25_U3e  #232 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Files import _coconut_op_U26_U3f_U3e  #232 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Oracle import addOracle  #236 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Oracle import addOracleCache  #236 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Oracle import addOracleHash  #236 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Oracle import askOracle  #236 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Oracle import askOracles  #236 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.OrderOnly import orderOnly  #243 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Rerun import alwaysRerun  #246 (line in Coconut source)
from prelude.Development.Shake.Internal.Run import getTargets  #249 (line in Coconut source)


__all__ = [  #254 (line in Coconut source)
    "liftIO",  #255 (line in Coconut source)
    "CmdLine",  #256 (line in Coconut source)
    "CmdResult",  #257 (line in Coconut source)
    "CmdTime",  #258 (line in Coconut source)
    "Exit",  #259 (line in Coconut source)
    "Process",  #260 (line in Coconut source)
    "Stderr",  #261 (line in Coconut source)
    "StderrBS",  #262 (line in Coconut source)
    "Stdout",  #263 (line in Coconut source)
    "StdoutBS",  #264 (line in Coconut source)
    "StdoutTrim",  #265 (line in Coconut source)
    "Stdouterr",  #266 (line in Coconut source)
    "StdouterrBS",  #267 (line in Coconut source)
    "addEnv",  #268 (line in Coconut source)
    "addPath",  #269 (line in Coconut source)
    "cmd",  #270 (line in Coconut source)
    "cmdIO",  #271 (line in Coconut source)
    "cmdIO_",  #272 (line in Coconut source)
    "cmd_",  #273 (line in Coconut source)
    "command",  #274 (line in Coconut source)
    "command_",  #275 (line in Coconut source)
    "shake",  #276 (line in Coconut source)
    "actionBracket",  #277 (line in Coconut source)
    "actionCatch",  #278 (line in Coconut source)
    "actionFinally",  #279 (line in Coconut source)
    "actionOnException",  #280 (line in Coconut source)
    "actionRetry",  #281 (line in Coconut source)
    "batch",  #282 (line in Coconut source)
    "forP",  #283 (line in Coconut source)
    "getProgress",  #284 (line in Coconut source)
    "getShakeOptions",  #285 (line in Coconut source)
    "getVerbosity",  #286 (line in Coconut source)
    "newCache",  #287 (line in Coconut source)
    "newCacheIO",  #288 (line in Coconut source)
    "newResource",  #289 (line in Coconut source)
    "newResourceIO",  #290 (line in Coconut source)
    "newThrottle",  #291 (line in Coconut source)
    "newThrottleIO",  #292 (line in Coconut source)
    "orderOnlyAction",  #293 (line in Coconut source)
    "par",  #294 (line in Coconut source)
    "parallel",  #295 (line in Coconut source)
    "putError",  #296 (line in Coconut source)
    "putInfo",  #297 (line in Coconut source)
    "putVerbose",  #298 (line in Coconut source)
    "putWarn",  #299 (line in Coconut source)
    "quietly",  #300 (line in Coconut source)
    "reschedule",  #301 (line in Coconut source)
    "Resource",  #302 (line in Coconut source)
    "runAfter",  #303 (line in Coconut source)
    "traced",  #304 (line in Coconut source)
    "unsafeExtraThread",  #305 (line in Coconut source)
    "withResource",  #306 (line in Coconut source)
    "withResources",  #307 (line in Coconut source)
    "withVerbosity",  #308 (line in Coconut source)
    "shakeArgs",  #309 (line in Coconut source)
    "shakeArgsOptionsWith",  #310 (line in Coconut source)
    "shakeArgsWith",  #311 (line in Coconut source)
    "shakeOptDescrs",  #312 (line in Coconut source)
    "AddEnv",  #313 (line in Coconut source)
    "AddPath",  #314 (line in Coconut source)
    "BinaryPipes",  #315 (line in Coconut source)
    "CloseFileHandles",  #316 (line in Coconut source)
    "CmdOption",  #317 (line in Coconut source)
    "Cwd",  #318 (line in Coconut source)
    "EchoStderr",  #319 (line in Coconut source)
    "EchoStdout",  #320 (line in Coconut source)
    "Env",  #321 (line in Coconut source)
    "FileStderr",  #322 (line in Coconut source)
    "FileStdin",  #323 (line in Coconut source)
    "FileStdout",  #324 (line in Coconut source)
    "InheritStdin",  #325 (line in Coconut source)
    "NoProcessGroup",  #326 (line in Coconut source)
    "RemEnv",  #327 (line in Coconut source)
    "Shell",  #328 (line in Coconut source)
    "Stdin",  #329 (line in Coconut source)
    "StdinBS",  #330 (line in Coconut source)
    "Timeout",  #331 (line in Coconut source)
    "Traced",  #332 (line in Coconut source)
    "UserCommand",  #333 (line in Coconut source)
    "WithStderr",  #334 (line in Coconut source)
    "WithStdout",  #335 (line in Coconut source)
    "RuleResult",  #336 (line in Coconut source)
    "Rules",  #337 (line in Coconut source)
    "action",  #338 (line in Coconut source)
    "addHelpSuffix",  #339 (line in Coconut source)
    "addTarget",  #340 (line in Coconut source)
    "alternatives",  #341 (line in Coconut source)
    "getShakeOptionsRules",  #342 (line in Coconut source)
    "priority",  #343 (line in Coconut source)
    "versioned",  #344 (line in Coconut source)
    "withTargetDocs",  #345 (line in Coconut source)
    "withoutActions",  #346 (line in Coconut source)
    "withoutTargets",  #347 (line in Coconut source)
    "addShakeExtra",  #348 (line in Coconut source)
    "copyFileChanged",  #349 (line in Coconut source)
    "copyFile_",  #350 (line in Coconut source)
    "getHashedShakeVersion",  #351 (line in Coconut source)
    "getShakeExtra",  #352 (line in Coconut source)
    "getShakeExtraRules",  #353 (line in Coconut source)
    "readFileLines",  #354 (line in Coconut source)
    "readFile_",  #355 (line in Coconut source)
    "withTempDir",  #356 (line in Coconut source)
    "withTempDirWithin",  #357 (line in Coconut source)
    "withTempFile",  #358 (line in Coconut source)
    "withTempFileWithin",  #359 (line in Coconut source)
    "writeFileChanged",  #360 (line in Coconut source)
    "writeFileLines",  #361 (line in Coconut source)
    "writeFile_",  #362 (line in Coconut source)
    "ShakeException",  #363 (line in Coconut source)
    "FilePattern",  #364 (line in Coconut source)
    "filePattern", "_coconut_op_U3c_U2f_U2f_U3e", "_coconut_op_U3f_U3d_U3d",  #365 (line in Coconut source)
    "historyDisable",  #368 (line in Coconut source)
    "Action",  #369 (line in Coconut source)
    "liftAction",  #370 (line in Coconut source)
    "Change",  #371 (line in Coconut source)
    "ChangeDigest",  #372 (line in Coconut source)
    "ChangeModtime",  #373 (line in Coconut source)
    "ChangeModtimeAndDigest",  #374 (line in Coconut source)
    "ChangeModtimeAndDigestInput",  #375 (line in Coconut source)
    "ChangeModtimeOrDigest",  #376 (line in Coconut source)
    "Diagnostic",  #377 (line in Coconut source)
    "Error",  #378 (line in Coconut source)
    "Info",  #379 (line in Coconut source)
    "Lint",  #380 (line in Coconut source)
    "LintBasic",  #381 (line in Coconut source)
    "Progress",  #382 (line in Coconut source)
    "Rebuild",  #383 (line in Coconut source)
    "RebuildLater",  #384 (line in Coconut source)
    "RebuildNormal",  #385 (line in Coconut source)
    "RebuildNow",  #386 (line in Coconut source)
    "ShakeOptions",  #387 (line in Coconut source)
    "Silent",  #388 (line in Coconut source)
    "Verbose",  #389 (line in Coconut source)
    "Verbosity",  #390 (line in Coconut source)
    "Warn",  #391 (line in Coconut source)
    "shakeOptions",  #392 (line in Coconut source)
    "progressDisplay",  #393 (line in Coconut source)
    "progressSimple",  #394 (line in Coconut source)
    "progressTitlebar",  #395 (line in Coconut source)
    "doesDirectoryExist",  #396 (line in Coconut source)
    "doesFileExist",  #397 (line in Coconut source)
    "getDirectoryContents",  #398 (line in Coconut source)
    "getDirectoryDirs",  #399 (line in Coconut source)
    "getDirectoryFiles",  #400 (line in Coconut source)
    "getDirectoryFilesIO",  #401 (line in Coconut source)
    "getEnv",  #402 (line in Coconut source)
    "getEnvError",  #403 (line in Coconut source)
    "getEnvWithDefault",  #404 (line in Coconut source)
    "removeFiles",  #405 (line in Coconut source)
    "removeFilesAfter",  #406 (line in Coconut source)
    "need",  #407 (line in Coconut source)
    "needHasChanged",  #408 (line in Coconut source)
    "needed",  #409 (line in Coconut source)
    "phony",  #410 (line in Coconut source)
    "phonys",  #411 (line in Coconut source)
    "produces",  #412 (line in Coconut source)
    "resultHasChanged",  #413 (line in Coconut source)
    "trackAllow",  #414 (line in Coconut source)
    "trackRead",  #415 (line in Coconut source)
    "trackWrite",  #416 (line in Coconut source)
    "want", "_coconut_op_U25_U3e", "_coconut_op_U3f_U3e", "_coconut_op_U7c_U25_U3e", "_coconut_op_U7e_U3e", "_coconut_op_U26_U25_U3e", "_coconut_op_U26_U3f_U3e",  #417 (line in Coconut source)
    "addOracle",  #424 (line in Coconut source)
    "addOracleCache",  #425 (line in Coconut source)
    "addOracleHash",  #426 (line in Coconut source)
    "askOracle",  #427 (line in Coconut source)
    "askOracles",  #428 (line in Coconut source)
    "orderOnly",  #429 (line in Coconut source)
    "alwaysRerun",  #430 (line in Coconut source)
    "getTargets"]  #431 (line in Coconut source)
