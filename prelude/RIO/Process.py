#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x569ab1ed

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/RIO/Process.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
RIO.Process: running other programs, from an environment that says how.

    @do
    async def version() -> RIO[SimpleApp, str]:
        out, _ = await withWorkingDir("/repo", proc("git", ["describe"], readProcess_))
        return pure(out.decode().strip())

A ProcessContext has the variables that programs get, the directory they run in,
and where they're looked for. proc finds the program, and logs what it runs,
with how long it took. The rest is System.Process.Typed.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)
import os as _os  #15 (line in Coconut source)
import sys as _sys  #16 (line in Coconut source)

from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.classes import liftIO  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.io import asIO  #20 (line in Coconut source)
from prelude.base.show import show  #21 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Control.Exception import throwIO  #23 (line in Coconut source)
from prelude.Control.Lens import Getter  #24 (line in Coconut source)
from prelude.Control.Lens import Lens  #24 (line in Coconut source)
from prelude.Control.Lens import field  #24 (line in Coconut source)
from prelude.Control.Lens import set as _set  #24 (line in Coconut source)
from prelude.Control.Lens import to  #24 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import lifted  #25 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import unlifted  #25 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local  #26 (line in Coconut source)
from prelude.Data.IORef import IORef  #27 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #27 (line in Coconut source)
from prelude.Data.IORef import newIORef  #27 (line in Coconut source)
from prelude.Data.IORef import readIORef  #27 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #27 (line in Coconut source)
from prelude.RIO.Internal import RIO  #28 (line in Coconut source)
from prelude.RIO.Internal import has  #28 (line in Coconut source)
from prelude.RIO.Internal import runRIO  #28 (line in Coconut source)
from prelude.RIO.Internal import view  #28 (line in Coconut source)
from prelude.RIO.Prelude.Logger import LogFunc  #29 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logDebug  #29 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logFuncAccentColorsL  #29 (line in Coconut source)
from prelude.RIO.Prelude.Logger import logFuncUseColorL  #29 (line in Coconut source)
from prelude.System.Exit import exitWith  #32 (line in Coconut source)
from prelude.UnliftIO.IO import getMonotonicTime  #33 (line in Coconut source)
import prelude.System.Process.Typed as _P  #34 (line in Coconut source)
from prelude.System.Process.Typed import ByteStringOutputException  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import ExitCodeException  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import Process  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import ProcessConfig  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import StreamSpec  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import byteStringInput  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import byteStringOutput  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import checkExitCodeSTM  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import closed  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import createPipe  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import getExitCodeSTM  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import getStderr  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import getStdin  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import getStdout  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import inherit  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import mkStreamSpec  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import setChildGroup  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import setChildUser  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import setCloseFds  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import setCreateGroup  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import setNewSession  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import setStderr  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import setStdin  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import setStdout  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import unsafeProcessHandle  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import useHandleClose  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import useHandleOpen  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.System.Process.Typed import waitExitCodeSTM  # NOQA (re-exported)  #35 (line in Coconut source)

if TYPE_CHECKING:  #66 (line in Coconut source)
    EnvVars = _coconut.TypeAliasType("EnvVars", 'T.Mapping[str, str]')  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    EnvVars = _coconut_type_alias('EnvVars', 'T.Mapping[str, str]', _coconut.globals())  #66 (line in Coconut source)



# Exceptions:


class ProcessException(Exception):  #72 (line in Coconut source)
    """
    data ProcessException
        = NoPathFound
        | ExecutableNotFound String [FilePath]
        | ExecutableNotFoundAt FilePath
        | PathsInvalidInPath [FilePath]
    -- its fields are its args
    """  #80 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  # type: ignore  #81 (line in Coconut source)
        return type(self) is type(other) and self.args == other.args  # type: ignore  #81 (line in Coconut source)


    def __hash__(self) -> int:  #83 (line in Coconut source)
        return hash((type(self), self.args))  #83 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #83 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #83 (line in Coconut source)

class NoPathFound(ProcessException):  #86 (line in Coconut source)
    """NoPathFound :: ProcessException"""  #87 (line in Coconut source)
    def __str__(self) -> str:  #88 (line in Coconut source)
        return "PATH not found in ProcessContext"  #88 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #88 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #88 (line in Coconut source)

class ExecutableNotFound(ProcessException):  #91 (line in Coconut source)
    """
    ExecutableNotFound :: String -> [FilePath] -> ProcessException
    -- a program's name, and where it isn't
    """  #95 (line in Coconut source)

    def __str__(self) -> str:  #97 (line in Coconut source)
        _coconut_where_name_0, _coconut_where_path_0 = self.args  #98 (line in Coconut source)


        return f"Executable named {_coconut_where_name_0} not found on path: {show(list(_coconut_where_path_0))}"  #97 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #95 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #95 (line in Coconut source)

class ExecutableNotFoundAt(ProcessException):  #101 (line in Coconut source)
    """ExecutableNotFoundAt :: FilePath -> ProcessException"""  #102 (line in Coconut source)
    def __str__(self) -> str:  #103 (line in Coconut source)
        return f"Did not find executable at specified path: {self.args[0]}"  #103 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #103 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

class PathsInvalidInPath(ProcessException):  #106 (line in Coconut source)
    """PathsInvalidInPath :: [FilePath] -> ProcessException"""  #107 (line in Coconut source)
    def __str__(self) -> str:  #108 (line in Coconut source)
        return "\n".join([  #108 (line in Coconut source)
            "Would need to add some paths to the PATH environment variable to continue, but they would be invalid "  #109 (line in Coconut source)
            + f"because they contain a {show(_os.pathsep)}.",  #110 (line in Coconut source)
            "Please fix the following paths and try again:",  #111 (line in Coconut source)
            *self.args[0],  #112 (line in Coconut source)
            ""])  #113 (line in Coconut source)


# Contexts:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #108 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #108 (line in Coconut source)

class ProcessContext(_coconut.typing.NamedTuple("ProcessContext", [("pcEnvVars", 'EnvVars'), ("pcPath", '_coconut.typing.Sequence[str]'), ("pcExeCache", 'IORef[T.Mapping[str, Either[ProcessException, str]]]'), ("pcExeExtensions", '_coconut.typing.Sequence[str]'), ("pcWorkingDir", 'Maybe[str]')])):  #120 (line in Coconut source)
    """
    data ProcessContext
    -- what programs are run in, and what has been found out about where they
    --  are
    """  #131 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('pcEnvVars', 'pcPath', 'pcExeCache', 'pcExeExtensions', 'pcWorkingDir')  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        pcEnvVars: EnvVars  #120 (line in Coconut source)
        pcPath: _coconut.typing.Sequence[str]  #120 (line in Coconut source)
        pcExeCache: IORef[T.Mapping[str, Either[ProcessException, str]]]  #120 (line in Coconut source)
        pcExeExtensions: _coconut.typing.Sequence[str]  #120 (line in Coconut source)
        pcWorkingDir: Maybe[str]  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pcEnvVars, pcPath, pcExeCache, pcExeExtensions, pcWorkingDir,) = _coconut.data_field_getters(5)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)

    def __repr__(self) -> str:  #132 (line in Coconut source)
        return "<ProcessContext>"  #132 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pcEnvVars', 'pcPath', 'pcExeCache', 'pcExeExtensions', 'pcWorkingDir'))  #132 (line in Coconut source)

_windows = _os.name == "nt"  #135 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _normalized(env: EnvVars) -> EnvVars:  #138 (line in Coconut source)
    """Windows doesn't care about the case of variables' names."""  #139 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({k.upper() if _windows else k: v for k, v in env.items()})  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normalized)  #138 (line in Coconut source)


@lifted  #143 (line in Coconut source)
@_coconut_tco  #144 (line in Coconut source)
def mkProcessContext(env: EnvVars) -> IO[ProcessContext]:  #144 (line in Coconut source)
    """
    mkProcessContext :: MonadIO m => EnvVars -> m ProcessContext
    """  #147 (line in Coconut source)
    _coconut_where_variables_0 = _normalized(env)  #157 (line in Coconut source)


#: mkDefaultProcessContext :: MonadIO m => m ProcessContext
#: -- with this program's own variables
    return _coconut_tail_call_of(newIORef(_coconut_frozendict()).__fmap__)(lambda cache: ProcessContext(  #148 (line in Coconut source)
        _coconut_where_variables_0,  #149 (line in Coconut source)
        ((".",) if _windows else ()) + tuple(filter(None, _coconut_where_variables_0.get("PATH", "").split(_os.pathsep))),  #150 (line in Coconut source)
        cache,  #151 (line in Coconut source)
        tuple(_coconut_where_variables_0.get("PATHEXT", ".COM;.EXE;.BAT;.CMD;.VBS;.VBE;.JS;.JSE;.WSF;.WSH;.MSC").split(";"))  #152 (line in Coconut source)
        if _windows  #153 (line in Coconut source)
        else ("",),  #154 (line in Coconut source)
        nothing))  #155 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkProcessContext)  #143 (line in Coconut source)


mkDefaultProcessContext: T.Any = liftIO(IO(lambda: dict(_os.environ)).__bind__(lambda env: asIO(mkProcessContext(env))))  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)

#: class HasProcessContext env where
#:     processContextL :: Lens' env ProcessContext
#: -- an environment that has a ProcessContext in it (see RIO.has), or that's one
processContextL: Lens = has(ProcessContext, "HasProcessContext", "__processContextL__")  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)

#: workingDirL :: HasProcessContext env => Lens' env (Maybe FilePath)
workingDirL: Lens = _coconut_forward_compose(field("pcWorkingDir"), processContextL)  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)

#: envVarsL :: HasProcessContext env => SimpleGetter env EnvVars
envVarsL: Getter = _coconut_forward_compose(to(((lambda _coconut_obj: _coconut_obj.pcEnvVars) if TYPE_CHECKING else _coconut.operator.attrgetter("pcEnvVars"))), processContextL)  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)

#: envVarsStringsL :: HasProcessContext env => SimpleGetter env [(String, String)]
envVarsStringsL: Getter = _coconut_forward_compose(to(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (tuple, 0, False))), envVarsL)  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)

#: exeSearchPathL :: HasProcessContext env => SimpleGetter env [FilePath]
exeSearchPathL: Getter = _coconut_forward_compose(to(((lambda _coconut_obj: _coconut_obj.pcPath) if TYPE_CHECKING else _coconut.operator.attrgetter("pcPath"))), processContextL)  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)

#: exeExtensions :: (MonadIO m, MonadReader env m, HasProcessContext env) => m [String]
#: -- what an executable's name can end in, on Windows
exeExtensions: T.Any = view(_coconut_forward_compose(to(((lambda _coconut_obj: _coconut_obj.pcExeExtensions) if TYPE_CHECKING else _coconut.operator.attrgetter("pcExeExtensions"))), processContextL))  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)


#: resetExeCache :: (MonadIO m, MonadReader env m, HasProcessContext env) => m ()
#: -- forgets where programs are, for when some have been installed
resetExeCache: T.Any = view(processContextL).__bind__(lambda pc: liftIO(writeIORef(pc.pcExeCache, _coconut_frozendict())))  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)


@lifted  #191 (line in Coconut source)
@_coconut_tco  #192 (line in Coconut source)
def modifyEnvVars(pc: ProcessContext, func: _coconut.typing.Callable[[EnvVars], EnvVars]) -> IO[ProcessContext]:  #192 (line in Coconut source)
    """
    modifyEnvVars :: MonadIO m => ProcessContext -> (EnvVars -> EnvVars) -> m ProcessContext
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(asIO(mkProcessContext(func(pc.pcEnvVars))).__fmap__)(_coconut.operator.methodcaller("_replace", pcWorkingDir=pc.pcWorkingDir))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyEnvVars)  #191 (line in Coconut source)


@do  #199 (line in Coconut source)
async def withModifyEnvVars(func: _coconut.typing.Callable[[EnvVars], EnvVars], inner: T.Any) -> T.Any:  #200 (line in Coconut source)
    """
    withModifyEnvVars :: (HasProcessContext env, MonadReader env m, MonadIO m) => (EnvVars -> EnvVars) -> m a -> m a
    """  #203 (line in Coconut source)
    pc = await view(processContextL)  #204 (line in Coconut source)
    changed = await modifyEnvVars(pc, func)  #205 (line in Coconut source)
    return local(_coconut_partial(_set, processContextL, changed), inner)  #206 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(withModifyEnvVars)  #199 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def lookupEnvFromContext(name: str) -> T.Any:  #209 (line in Coconut source)
    """
    lookupEnvFromContext :: (MonadReader env m, HasProcessContext env) => Text -> m (Maybe Text)
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(view)(_coconut_forward_compose(to(lambda env: Just(env[name]) if name in env else nothing), envVarsL))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupEnvFromContext)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def withWorkingDir(path: str, inner: T.Any) -> T.Any:  #216 (line in Coconut source)
    """
    withWorkingDir :: (HasProcessContext env, MonadReader env m, MonadIO m) => FilePath -> m a -> m a
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(local)(_coconut_partial(_set, workingDirL, Just(path)), inner)  #220 (line in Coconut source)


# Finding programs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withWorkingDir)  #216 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _is_executable(path: str) -> bool:  #226 (line in Coconut source)
    if TYPE_CHECKING:  #227 (line in Coconut source)
        return _os.path.isfile(path) and (_windows or _os.access(path, _os.X_OK))  #227 (line in Coconut source)
    else:  #227 (line in Coconut source)
        _coconut_tail_operand_0 = _os.path.isfile(path)  #227 (line in Coconut source)
        if not _coconut_tail_operand_0:  #227 (line in Coconut source)
            return _coconut_tail_operand_0  #227 (line in Coconut source)
        if _windows:  #227 (line in Coconut source)
            return _windows  #227 (line in Coconut source)
        return _coconut_tail_call_of(_os.access)(path, _os.X_OK)  #227 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_executable)  #226 (line in Coconut source)


def _executables(pc: ProcessContext, path: str) -> _coconut.typing.Iterable[str]:  #230 (line in Coconut source)
    """The absolute paths of the executables that a path could mean."""  #231 (line in Coconut source)
    return (  #232 (line in Coconut source)
        (map)(_os.path.abspath,  #235 (line in Coconut source)
        (filter)(_is_executable, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #234 (line in Coconut source)
        (lambda: ([path,] if _windows and _os.path.splitext(path)[1] else []), lambda: map((_coconut_left_section(_coconut.operator.add, path)), pc.pcExeExtensions)))))))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_executables)  #230 (line in Coconut source)


def _found_at(paths: _coconut.typing.Iterable[str], otherwise: ProcessException) -> Either[ProcessException, str]:  #239 (line in Coconut source)
    return next((Right(path) for path in paths), Left(otherwise))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found_at)  #239 (line in Coconut source)


def _is_path(name: str) -> bool:  #243 (line in Coconut source)
    return bool(_os.path.dirname(name))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_path)  #243 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _find_in(pc: ProcessContext, name: str) -> Either[ProcessException, str]:  #246 (line in Coconut source)
    if _is_path(name):  #247 (line in Coconut source)
        return _coconut_tail_call_of(_found_at)(_executables(pc, name), ExecutableNotFoundAt(name))  #248 (line in Coconut source)
    return _coconut_tail_call_of(_found_at)(  #249 (line in Coconut source)
        (path for directory in pc.pcPath for path in _executables(pc, _os.path.join(directory, name))),  #250 (line in Coconut source)
        ExecutableNotFound(name, tuple(pc.pcPath)))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_in)  #246 (line in Coconut source)


@do  #255 (line in Coconut source)
async def _find(pc: ProcessContext, name: str) -> IO[Either[ProcessException, str]]:  #256 (line in Coconut source)
    known = await readIORef(pc.pcExeCache)  #257 (line in Coconut source)
    if name in known:  #258 (line in Coconut source)
        return pure(known[name])  #259 (line in Coconut source)
    found = await IO(lambda: _find_in(pc, name))  #260 (line in Coconut source)
    if not _is_path(name):  #261 (line in Coconut source)
        await atomicModifyIORef(pc.pcExeCache, lambda cache: (frozendict({**cache, name: found}), ()))  #262 (line in Coconut source)
    return pure(found)  #263 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #255 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def findExecutable(name: str) -> T.Any:  #266 (line in Coconut source)
    """
    findExecutable :: (MonadIO m, MonadReader env m, HasProcessContext env) => String -> m (Either ProcessException FilePath)
    -- the absolute path of a program (or of a path to one)
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(view(processContextL).__bind__)(lambda pc: liftIO(_find(pc, name)))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findExecutable)  #266 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def doesExecutableExist(name: str) -> T.Any:  #274 (line in Coconut source)
    """
    doesExecutableExist :: (MonadIO m, MonadReader env m, HasProcessContext env) => String -> m Bool
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(findExecutable(name).__fmap__)(_coconut_complex_partial(isinstance, {1: Right}, 2, ()))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesExecutableExist)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def augmentPath(dirs: _coconut.typing.Sequence[str], path: Maybe[str]) -> Either[ProcessException, str]:  #281 (line in Coconut source)
    """
    augmentPath :: [FilePath] -> Maybe Text -> Either ProcessException Text
    -- directories, in front of a PATH
    """  #285 (line in Coconut source)
    _coconut_where_illegal_0 = [d for d in dirs if _os.pathsep in d]  #290 (line in Coconut source)


    if _coconut_where_illegal_0:  #286 (line in Coconut source)
        return _coconut_tail_call_of(Left)(PathsInvalidInPath(_coconut_where_illegal_0))  #286 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_os.pathsep.join([  #286 (line in Coconut source)
        *(d.rstrip(_os.sep) or d for d in dirs),  #287 (line in Coconut source)
        *([path.x,] if (isinstance)(path, Just) else [])]))  #288 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(augmentPath)  #281 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def augmentPathMap_(name: str, dirs: _coconut.typing.Sequence[str], env: EnvVars) -> Either[ProcessException, EnvVars]:  #293 (line in Coconut source)
    """
    augmentPathMap' :: Text -> [FilePath] -> EnvVars -> Either ProcessException EnvVars
    """  #296 (line in Coconut source)
    _coconut_where_variables_1 = _normalized(env)  #300 (line in Coconut source)


    return _coconut_tail_call_of(augmentPath(dirs, Just(_coconut_where_variables_1[name]) if name in _coconut_where_variables_1 else nothing).__fmap__)(  #297 (line in Coconut source)
        lambda path: frozendict({**_coconut_where_variables_1, name: path}))  #298 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(augmentPathMap_)  #293 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def augmentPathMap(dirs: _coconut.typing.Sequence[str], env: EnvVars) -> Either[ProcessException, EnvVars]:  #303 (line in Coconut source)
    """
    augmentPathMap :: [FilePath] -> EnvVars -> Either ProcessException EnvVars
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(augmentPathMap_)("PATH", dirs, env)  #307 (line in Coconut source)


# Running programs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(augmentPathMap)  #303 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def showProcessArgDebug(arg: str) -> str:  #313 (line in Coconut source)
    """
    showProcessArgDebug :: String -> Text
    -- an argument, in quotes if it needs them
    """  #317 (line in Coconut source)
    if not arg or " " in arg or '"' in arg:  #318 (line in Coconut source)
        return _coconut_tail_call_of(show)(arg)  #318 (line in Coconut source)
    return arg  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showProcessArgDebug)  #313 (line in Coconut source)


@do  #321 (line in Coconut source)
async def _prepare(pc: ProcessContext, name: str) -> IO[str]:  #322 (line in Coconut source)
    """The path of a program, with its working directory made if it isn't there."""  #323 (line in Coconut source)
    _coconut_case_match_to_0 = await _find(pc, name)  #324 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #325 (line in Coconut source)
    if TYPE_CHECKING:  #325 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #325 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_sentinel  #325 (line in Coconut source)
        e = _coconut_sentinel  #325 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #325 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #325 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #325 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_0[0]  #325 (line in Coconut source)
            _coconut_case_match_check_0 = True  #325 (line in Coconut source)
    if _coconut_case_match_check_0:  #325 (line in Coconut source)
        e = _coconut_match_set_name_e  #325 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #325 (line in Coconut source)
        return throwIO(e)  #326 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #327 (line in Coconut source)
        if TYPE_CHECKING:  #327 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #327 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_sentinel  #327 (line in Coconut source)
            path = _coconut_sentinel  #327 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #327 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #327 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_1[0]  #327 (line in Coconut source)
                _coconut_case_match_check_0 = True  #327 (line in Coconut source)
        if _coconut_case_match_check_0:  #327 (line in Coconut source)
            path = _coconut_match_set_name_path  #327 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #327 (line in Coconut source)
            await IO(lambda: _os.makedirs(pc.pcWorkingDir.x, exist_ok=True) if (isinstance)(pc.pcWorkingDir, Just) else ())  #328 (line in Coconut source)
            return pure(path)  #329 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #324 (line in Coconut source)
        if TYPE_CHECKING:  #324 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #324 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #324 (line in Coconut source)
                _coconut.match_already_handled()  #324 (line in Coconut source)
            else:  #324 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #324 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepare)  #321 (line in Coconut source)


@do  #332 (line in Coconut source)
async def _timed(directory: Maybe[str], command: str, inner: T.Any) -> T.Any:  #333 (line in Coconut source)
    """Logs a command, and how long it takes to do inner, which runs it."""  #334 (line in Coconut source)
    await logDebug(f"Run process{f' within {directory.x}' if (isinstance)(directory, Just) else ''}: {command}")  #335 (line in Coconut source)
    start = await getMonotonicTime  #336 (line in Coconut source)
    result = await inner  #337 (line in Coconut source)
    end = await getMonotonicTime  #338 (line in Coconut source)
    use_color = await view(logFuncUseColorL)  #339 (line in Coconut source)
    accent = await view(logFuncAccentColorsL)  #340 (line in Coconut source)
    took = f"{round((end - start) * 1000)}ms"  #341 (line in Coconut source)
    await logDebug(f"Process finished in {accent(0) + took + _reset if use_color else took}: {command}")  #342 (line in Coconut source)
    return pure(result)  #343 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed)  #332 (line in Coconut source)


_reset = "\x1b[0m"  #346 (line in Coconut source)


def _command(path: str, args: _coconut.typing.Sequence[str]) -> str:  #349 (line in Coconut source)
    return " ".join([path, *map(showProcessArgDebug, args)])  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command)  #349 (line in Coconut source)


@do  #352 (line in Coconut source)
async def proc(name: str, args: _coconut.typing.Sequence[str], inner: _coconut.typing.Callable[[ProcessConfig[Unit, Unit, Unit]], T.Any]) -> T.Any:  #353 (line in Coconut source)
    """
    proc :: (HasProcessContext env, HasLogFunc env, MonadReader env m, MonadIO m, HasCallStack) => FilePath -> [String] -> (ProcessConfig () () () -> m a) -> m a
    -- gives a function the configuration that runs a program with arguments,
    --  in the working directory and with the variables of the environment
    """  #358 (line in Coconut source)
    pc = await view(processContextL)  #359 (line in Coconut source)
    path = await liftIO(_prepare(pc, name))  #360 (line in Coconut source)
    config = _P.setEnv(pc.pcEnvVars, _P.proc(path, args))  #361 (line in Coconut source)
    return _timed(  #362 (line in Coconut source)
        pc.pcWorkingDir,  #363 (line in Coconut source)
        _command(path, args),  #364 (line in Coconut source)
        inner(_P.setWorkingDir(pc.pcWorkingDir.x, config) if (isinstance)(pc.pcWorkingDir, Just) else config))  #365 (line in Coconut source)


# (the functions that run them, in any monad that they work in)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(proc)  #352 (line in Coconut source)


startProcess = lifted(_P.startProcess)  #370 (line in Coconut source)
stopProcess = lifted(_P.stopProcess)  #371 (line in Coconut source)
withProcessWait = unlifted(_P.withProcessWait, 1)  #372 (line in Coconut source)
withProcessWait_ = unlifted(_P.withProcessWait_, 1)  #373 (line in Coconut source)
withProcessTerm = unlifted(_P.withProcessTerm, 1)  #374 (line in Coconut source)
withProcessTerm_ = unlifted(_P.withProcessTerm_, 1)  #375 (line in Coconut source)
withProcess = withProcessTerm  #376 (line in Coconut source)
withProcess_ = withProcessTerm_  #377 (line in Coconut source)
runProcess = lifted(_P.runProcess)  #378 (line in Coconut source)
runProcess_ = lifted(_P.runProcess_)  #379 (line in Coconut source)
readProcess = lifted(_P.readProcess)  #380 (line in Coconut source)
readProcess_ = lifted(_P.readProcess_)  #381 (line in Coconut source)
readProcessStdout = lifted(_P.readProcessStdout)  #382 (line in Coconut source)
readProcessStdout_ = lifted(_P.readProcessStdout_)  #383 (line in Coconut source)
readProcessStderr = lifted(_P.readProcessStderr)  #384 (line in Coconut source)
readProcessStderr_ = lifted(_P.readProcessStderr_)  #385 (line in Coconut source)
waitExitCode = lifted(_P.waitExitCode)  #386 (line in Coconut source)
getExitCode = lifted(_P.getExitCode)  #387 (line in Coconut source)
checkExitCode = lifted(_P.checkExitCode)  #388 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def execSpawn(name: str, args: _coconut.typing.Sequence[str]) -> T.Any:  #391 (line in Coconut source)
    """
    execSpawn :: (HasProcessContext env, HasLogFunc env) => String -> [String] -> RIO env a
    -- runs a program with this one's input, and then exits as it did
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(proc(name, args, _coconut_base_compose(_coconut_partial(setStdin, inherit), (runProcess, 0, False))).__bind__)(_coconut_base_compose(exitWith, (liftIO, 0, False)))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execSpawn)  #391 (line in Coconut source)


def _replace_with(directory: Maybe[str], path: str, args: _coconut.typing.Sequence[str], env: EnvVars) -> T.NoReturn:  #399 (line in Coconut source)
    if (isinstance)(directory, Just):  #400 (line in Coconut source)
        _os.chdir(directory.x)  #401 (line in Coconut source)
    _sys.stdout.flush()  #402 (line in Coconut source)
    _sys.stderr.flush()  #403 (line in Coconut source)
    _os.execve(path, [path, *args], dict(env))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replace_with)  #399 (line in Coconut source)


@do  #407 (line in Coconut source)
async def _exec(name: str, args: _coconut.typing.Sequence[str]) -> T.Any:  #408 (line in Coconut source)
    pc = await view(processContextL)  #409 (line in Coconut source)
    path = await liftIO(_prepare(pc, name))  #410 (line in Coconut source)
    return _timed(  #411 (line in Coconut source)
        pc.pcWorkingDir,  #412 (line in Coconut source)
        _command(path, args),  #413 (line in Coconut source)
        liftIO(IO(lambda: _replace_with(pc.pcWorkingDir, path, args, pc.pcEnvVars))))  #414 (line in Coconut source)


#: exec :: (HasProcessContext env, HasLogFunc env) => String -> [String] -> RIO env b
#: -- replaces this program with another one (or on Windows, execSpawn)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exec)  #407 (line in Coconut source)


exec: _coconut.typing.Callable[[str, _coconut.typing.Sequence[str]], T.Any] = execSpawn if _windows else _exec  #420 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #420 (line in Coconut source)


class LoggedProcessContext(_coconut.typing.NamedTuple("LoggedProcessContext", [("context", 'ProcessContext'), ("log", 'LogFunc')])):  #423 (line in Coconut source)
    """
    data LoggedProcessContext = LoggedProcessContext ProcessContext LogFunc
    """  #426 (line in Coconut source)


    __slots__ = ()  #423 (line in Coconut source)
    _coconut_is_data = True  #423 (line in Coconut source)
    __match_args__ = ('context', 'log')  #423 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #423 (line in Coconut source)
    def __eq__(self, other):  #423 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #423 (line in Coconut source)
    def __hash__(self):  #423 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #423 (line in Coconut source)
    if not TYPE_CHECKING:  #423 (line in Coconut source)
        context: ProcessContext  #423 (line in Coconut source)
        log: LogFunc  #423 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #423 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #423 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #423 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #423 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #423 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (context, log,) = _coconut.data_field_getters(2)  #423 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #423 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('context', 'log'))  #423 (line in Coconut source)

@_coconut_tco  #429 (line in Coconut source)
def withProcessContextNoLogging(inner: RIO[LoggedProcessContext, T.Any]) -> T.Any:  #429 (line in Coconut source)
    """
    withProcessContextNoLogging :: MonadIO m => RIO LoggedProcessContext a -> m a
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(mkDefaultProcessContext.__bind__)(lambda pc: liftIO(runRIO(LoggedProcessContext(pc, LogFunc.__mempty__()), inner)))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessContextNoLogging)  #429 (line in Coconut source)


__all__ = [  #436 (line in Coconut source)
    "ProcessException",  #437 (line in Coconut source)
    "NoPathFound",  #438 (line in Coconut source)
    "ExecutableNotFound",  #439 (line in Coconut source)
    "ExecutableNotFoundAt",  #440 (line in Coconut source)
    "PathsInvalidInPath",  #441 (line in Coconut source)
    "ProcessContext",  #442 (line in Coconut source)
    "mkProcessContext",  #443 (line in Coconut source)
    "mkDefaultProcessContext",  #444 (line in Coconut source)
    "processContextL",  #445 (line in Coconut source)
    "workingDirL",  #446 (line in Coconut source)
    "envVarsL",  #447 (line in Coconut source)
    "envVarsStringsL",  #448 (line in Coconut source)
    "exeSearchPathL",  #449 (line in Coconut source)
    "exeExtensions",  #450 (line in Coconut source)
    "resetExeCache",  #451 (line in Coconut source)
    "modifyEnvVars",  #452 (line in Coconut source)
    "withModifyEnvVars",  #453 (line in Coconut source)
    "lookupEnvFromContext",  #454 (line in Coconut source)
    "withWorkingDir",  #455 (line in Coconut source)
    "findExecutable",  #456 (line in Coconut source)
    "doesExecutableExist",  #457 (line in Coconut source)
    "augmentPath",  #458 (line in Coconut source)
    "augmentPathMap_",  #459 (line in Coconut source)
    "augmentPathMap",  #460 (line in Coconut source)
    "showProcessArgDebug",  #461 (line in Coconut source)
    "proc",  #462 (line in Coconut source)
    "startProcess",  #463 (line in Coconut source)
    "stopProcess",  #464 (line in Coconut source)
    "withProcessWait",  #465 (line in Coconut source)
    "withProcessWait_",  #466 (line in Coconut source)
    "withProcessTerm",  #467 (line in Coconut source)
    "withProcessTerm_",  #468 (line in Coconut source)
    "withProcess",  #469 (line in Coconut source)
    "withProcess_",  #470 (line in Coconut source)
    "runProcess",  #471 (line in Coconut source)
    "runProcess_",  #472 (line in Coconut source)
    "readProcess",  #473 (line in Coconut source)
    "readProcess_",  #474 (line in Coconut source)
    "readProcessStdout",  #475 (line in Coconut source)
    "readProcessStdout_",  #476 (line in Coconut source)
    "readProcessStderr",  #477 (line in Coconut source)
    "readProcessStderr_",  #478 (line in Coconut source)
    "waitExitCode",  #479 (line in Coconut source)
    "getExitCode",  #480 (line in Coconut source)
    "checkExitCode",  #481 (line in Coconut source)
    "execSpawn",  #482 (line in Coconut source)
    "exec",  #483 (line in Coconut source)
    "LoggedProcessContext",  #484 (line in Coconut source)
    "withProcessContextNoLogging"]  #485 (line in Coconut source)
