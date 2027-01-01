#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf57ac6ab

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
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
from prelude.System.FilePath import dropTrailingPathSeparator  #35 (line in Coconut source)
from prelude.System.Process.Typed import ByteStringOutputException  #36 (line in Coconut source)
from prelude.System.Process.Typed import ExitCodeException  #36 (line in Coconut source)
from prelude.System.Process.Typed import Process  #36 (line in Coconut source)
from prelude.System.Process.Typed import ProcessConfig  #36 (line in Coconut source)
from prelude.System.Process.Typed import StreamSpec  #36 (line in Coconut source)
from prelude.System.Process.Typed import byteStringInput  #36 (line in Coconut source)
from prelude.System.Process.Typed import byteStringOutput  #36 (line in Coconut source)
from prelude.System.Process.Typed import checkExitCodeSTM  #36 (line in Coconut source)
from prelude.System.Process.Typed import closed  #36 (line in Coconut source)
from prelude.System.Process.Typed import createPipe  #36 (line in Coconut source)
from prelude.System.Process.Typed import getExitCodeSTM  #36 (line in Coconut source)
from prelude.System.Process.Typed import getStderr  #36 (line in Coconut source)
from prelude.System.Process.Typed import getStdin  #36 (line in Coconut source)
from prelude.System.Process.Typed import getStdout  #36 (line in Coconut source)
from prelude.System.Process.Typed import inherit  #36 (line in Coconut source)
from prelude.System.Process.Typed import mkStreamSpec  #36 (line in Coconut source)
from prelude.System.Process.Typed import setChildGroup  #36 (line in Coconut source)
from prelude.System.Process.Typed import setChildUser  #36 (line in Coconut source)
from prelude.System.Process.Typed import setCloseFds  #36 (line in Coconut source)
from prelude.System.Process.Typed import setCreateGroup  #36 (line in Coconut source)
from prelude.System.Process.Typed import setNewSession  #36 (line in Coconut source)
from prelude.System.Process.Typed import setStderr  #36 (line in Coconut source)
from prelude.System.Process.Typed import setStdin  #36 (line in Coconut source)
from prelude.System.Process.Typed import setStdout  #36 (line in Coconut source)
from prelude.System.Process.Typed import unsafeProcessHandle  #36 (line in Coconut source)
from prelude.System.Process.Typed import useHandleClose  #36 (line in Coconut source)
from prelude.System.Process.Typed import useHandleOpen  #36 (line in Coconut source)
from prelude.System.Process.Typed import waitExitCodeSTM  #36 (line in Coconut source)

if TYPE_CHECKING:  #67 (line in Coconut source)
    EnvVars = _coconut.TypeAliasType("EnvVars", 'T.Mapping[str, str]')  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    EnvVars = _coconut_type_alias('EnvVars', 'T.Mapping[str, str]', _coconut.globals())  #67 (line in Coconut source)



# Exceptions:


class ProcessException(Exception):  #73 (line in Coconut source)
    """
    data ProcessException
        = NoPathFound
        | ExecutableNotFound String [FilePath]
        | ExecutableNotFoundAt FilePath
        | PathsInvalidInPath [FilePath]
    -- its fields are its args
    """  #81 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  # type: ignore  #82 (line in Coconut source)
        return type(self) is type(other) and self.args == other.args  # type: ignore  #82 (line in Coconut source)


    def __hash__(self) -> int:  #84 (line in Coconut source)
        return hash((type(self), self.args))  #84 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #84 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #84 (line in Coconut source)

class NoPathFound(ProcessException):  #87 (line in Coconut source)
    """NoPathFound :: ProcessException"""  #88 (line in Coconut source)
    def __str__(self) -> str:  #89 (line in Coconut source)
        return "PATH not found in ProcessContext"  #89 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #89 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #89 (line in Coconut source)

class ExecutableNotFound(ProcessException):  #92 (line in Coconut source)
    """
    ExecutableNotFound :: String -> [FilePath] -> ProcessException
    -- a program's name, and where it isn't
    """  #96 (line in Coconut source)

    def __str__(self) -> str:  #98 (line in Coconut source)
        _coconut_where_name_0, _coconut_where_path_0 = self.args  #101 (line in Coconut source)


        return (f"Executable named {_coconut_where_name_0} not found on path: {show(list(_coconut_where_path_0))}")  #99 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #101 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #101 (line in Coconut source)

class ExecutableNotFoundAt(ProcessException):  #104 (line in Coconut source)
    """ExecutableNotFoundAt :: FilePath -> ProcessException"""  #105 (line in Coconut source)

    def __str__(self) -> str:  #107 (line in Coconut source)
        return (f"Did not find executable at specified path: {self.args[0]}")  #108 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #107 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #107 (line in Coconut source)

class PathsInvalidInPath(ProcessException):  #112 (line in Coconut source)
    """PathsInvalidInPath :: [FilePath] -> ProcessException"""  #113 (line in Coconut source)

    def __str__(self) -> str:  #115 (line in Coconut source)
        return "\n".join([  #115 (line in Coconut source)
            "Would need to add some paths to the PATH environment variable to continue, but they would be invalid "  #116 (line in Coconut source)
            + f"because they contain a {show(_os.pathsep)}.",  #117 (line in Coconut source)
            "Please fix the following paths and try again:",  #118 (line in Coconut source)
            *self.args[0],  #119 (line in Coconut source)
            ""])  #120 (line in Coconut source)


    # Contexts:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #115 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #115 (line in Coconut source)

class ProcessContext(_coconut.NamedTuple("ProcessContext", [("pcEnvVars", 'EnvVars'), ("pcPath", '_coconut.typing.Sequence[str]'), ("pcExeCache", 'IORef[T.Mapping[str, Either[ProcessException, str]]]'), ("pcExeExtensions", '_coconut.typing.Sequence[str]'), ("pcWorkingDir", 'Maybe[str]')])):  #127 (line in Coconut source)
    """
    data ProcessContext
    -- what programs are run in, and what has been found out about where they
    --  are
    """  #138 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('pcEnvVars', 'pcPath', 'pcExeCache', 'pcExeExtensions', 'pcWorkingDir')  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        pcEnvVars: EnvVars  #127 (line in Coconut source)
        pcPath: _coconut.typing.Sequence[str]  #127 (line in Coconut source)
        pcExeCache: IORef[T.Mapping[str, Either[ProcessException, str]]]  #127 (line in Coconut source)
        pcExeExtensions: _coconut.typing.Sequence[str]  #127 (line in Coconut source)
        pcWorkingDir: Maybe[str]  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pcEnvVars, pcPath, pcExeCache, pcExeExtensions, pcWorkingDir,) = _coconut.data_field_getters(5)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)

    def __repr__(self) -> str:  #139 (line in Coconut source)
        return "<ProcessContext>"  #139 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pcEnvVars', 'pcPath', 'pcExeCache', 'pcExeExtensions', 'pcWorkingDir'))  #139 (line in Coconut source)

_windows = _os.name == "nt"  #142 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _normalized(env: EnvVars) -> EnvVars:  #145 (line in Coconut source)
    """Windows doesn't care about the case of variables' names."""  #146 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({k.upper() if _windows else k: v for k, v in env.items()})  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normalized)  #145 (line in Coconut source)


@lifted  #150 (line in Coconut source)
@_coconut_tco  #151 (line in Coconut source)
@_coconut_lazy_annotated  #151 (line in Coconut source)
def mkProcessContext(env: EnvVars) -> IO[ProcessContext]:  #151 (line in Coconut source)
    """
    mkProcessContext :: MonadIO m => EnvVars -> m ProcessContext
    """  #154 (line in Coconut source)
    _coconut_where_variables_0 = _normalized(env)  #170 (line in Coconut source)


    #: mkDefaultProcessContext :: MonadIO m => m ProcessContext
    #: -- with this program's own variables
    return _coconut_tail_call_of(newIORef(_coconut_frozendict()).__fmap__)(lambda cache: ProcessContext(  #155 (line in Coconut source)
        _coconut_where_variables_0,  #156 (line in Coconut source)
        ((".",) if _windows else ()) + tuple(  #157 (line in Coconut source)
            _coconut.filter(None, _coconut_where_variables_0.get("PATH", "").split(_os.pathsep))),  #158 (line in Coconut source)
        cache,  #160 (line in Coconut source)
        tuple(  #161 (line in Coconut source)
            _coconut_where_variables_0.get(  #162 (line in Coconut source)
                "PATHEXT", ".COM;.EXE;.BAT;.CMD;.VBS;.VBE;.JS;.JSE;.WSF;.WSH;.MSC"  #163 (line in Coconut source)
            ).split(";"))  #164 (line in Coconut source)
        if _windows  #166 (line in Coconut source)
        else ("",),  #167 (line in Coconut source)
        nothing))  #168 (line in Coconut source)


mkDefaultProcessContext: T.Any = liftIO(  #175 (line in Coconut source)
    IO(lambda: dict(_os.environ)).__bind__(lambda env: asIO(mkProcessContext(env))))  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)

#: class HasProcessContext env where
#:     processContextL :: Lens' env ProcessContext
#: -- an environment that has a ProcessContext in it (see RIO.has), or that's one
processContextL: Lens = has(ProcessContext, "HasProcessContext", "__processContextL__")  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)

#: workingDirL :: HasProcessContext env => Lens' env (Maybe FilePath)
workingDirL: Lens = _coconut_forward_compose(field("pcWorkingDir"), processContextL)  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)

#: envVarsL :: HasProcessContext env => SimpleGetter env EnvVars
envVarsL: Getter = _coconut_forward_compose(to(((lambda _coconut_obj: _coconut_obj.pcEnvVars) if TYPE_CHECKING else _coconut.operator.attrgetter("pcEnvVars"))), processContextL)  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)

#: envVarsStringsL :: HasProcessContext env => SimpleGetter env [(String, String)]
envVarsStringsL: Getter = _coconut_forward_compose(to(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (tuple, 0, False))), envVarsL)  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)

#: exeSearchPathL :: HasProcessContext env => SimpleGetter env [FilePath]
exeSearchPathL: Getter = _coconut_forward_compose(to(((lambda _coconut_obj: _coconut_obj.pcPath) if TYPE_CHECKING else _coconut.operator.attrgetter("pcPath"))), processContextL)  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)

#: exeExtensions :: (MonadIO m, MonadReader env m, HasProcessContext env) => m [String]
#: -- what an executable's name can end in, on Windows
exeExtensions: T.Any = view(_coconut_forward_compose(to(((lambda _coconut_obj: _coconut_obj.pcExeExtensions) if TYPE_CHECKING else _coconut.operator.attrgetter("pcExeExtensions"))), processContextL))  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)


#: resetExeCache :: (MonadIO m, MonadReader env m, HasProcessContext env) => m ()
#: -- forgets where programs are, for when some have been installed
resetExeCache: T.Any = view(processContextL).__bind__(  #203 (line in Coconut source)
    lambda pc: liftIO(writeIORef(pc.pcExeCache, _coconut_frozendict())))  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)


@lifted  #208 (line in Coconut source)
@_coconut_tco  #209 (line in Coconut source)
@_coconut_lazy_annotated  #209 (line in Coconut source)
def modifyEnvVars(pc: ProcessContext, func: _coconut.typing.Callable[[EnvVars], EnvVars]) -> IO[ProcessContext]:  #209 (line in Coconut source)
    """
    modifyEnvVars :: MonadIO m => ProcessContext -> (EnvVars -> EnvVars) -> m ProcessContext
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(asIO(mkProcessContext(func(pc.pcEnvVars))).__fmap__)(  #213 (line in Coconut source)
        _coconut.operator.methodcaller("_replace", pcWorkingDir=pc.pcWorkingDir))  #214 (line in Coconut source)



@do  #218 (line in Coconut source)
@_coconut_lazy_annotated  #219 (line in Coconut source)
async def withModifyEnvVars(func: _coconut.typing.Callable[[EnvVars], EnvVars], inner: T.Any) -> T.Any:  #219 (line in Coconut source)
    """
    withModifyEnvVars :: (HasProcessContext env, MonadReader env m, MonadIO m) => (EnvVars -> EnvVars) -> m a -> m a
    """  #222 (line in Coconut source)
    pc = await view(processContextL)  #223 (line in Coconut source)
    changed = await modifyEnvVars(pc, func)  #224 (line in Coconut source)
    return local(_coconut_partial(_set, processContextL, changed), inner)  #225 (line in Coconut source)



@_coconut_tco  #228 (line in Coconut source)
def lookupEnvFromContext(name: str) -> T.Any:  #228 (line in Coconut source)
    """
    lookupEnvFromContext :: (MonadReader env m, HasProcessContext env) => Text -> m (Maybe Text)
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(view)(_coconut_forward_compose(to(lambda env: Just(env[name]) if name in env else nothing), envVarsL))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupEnvFromContext)  #228 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def withWorkingDir(path: str, inner: T.Any) -> T.Any:  #235 (line in Coconut source)
    """
    withWorkingDir :: (HasProcessContext env, MonadReader env m, MonadIO m) => FilePath -> m a -> m a
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(local)(_coconut_partial(_set, workingDirL, Just(path)), inner)  #239 (line in Coconut source)


# Finding programs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withWorkingDir)  #235 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _is_executable(path: str) -> bool:  #245 (line in Coconut source)
    if TYPE_CHECKING:  #246 (line in Coconut source)
        return _os.path.isfile(path) and (_windows or _os.access(path, _os.X_OK))  #246 (line in Coconut source)
    else:  #246 (line in Coconut source)
        _coconut_tail_operand_0 = _os.path.isfile(path)  #246 (line in Coconut source)
        if not _coconut_tail_operand_0:  #246 (line in Coconut source)
            return _coconut_tail_operand_0  #246 (line in Coconut source)
        if _windows:  #246 (line in Coconut source)
            return _windows  #246 (line in Coconut source)
        return _coconut_tail_call_of(_os.access)(path, _os.X_OK)  #246 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_executable)  #245 (line in Coconut source)


def _executables(pc: ProcessContext, path: str) -> _coconut.typing.Iterable[str]:  #249 (line in Coconut source)
    """The absolute paths of the executables that a path could mean."""  #250 (line in Coconut source)
    return (  #251 (line in Coconut source)
        (map)(_os.path.abspath,  #256 (line in Coconut source)
        (filter)(_is_executable, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #255 (line in Coconut source)
        (lambda: ([path,] if _windows and _os.path.splitext(path)[1] else []), lambda: map(  #252 (line in Coconut source)
            (_coconut_left_section(_coconut.operator.add, path)), pc.pcExeExtensions)))))))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_executables)  #249 (line in Coconut source)


def _found_at(  #260 (line in Coconut source)
    paths: _coconut.typing.Iterable[str],  #261 (line in Coconut source)
    otherwise: ProcessException  #262 (line in Coconut source)
    ) -> Either[ProcessException, str]:  #263 (line in Coconut source)
    return next((Right(path) for path in paths), Left(otherwise))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found_at)  #260 (line in Coconut source)


def _is_path(name: str) -> bool:  #267 (line in Coconut source)
    return bool(_os.path.dirname(name))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_path)  #267 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def _find_in(pc: ProcessContext, name: str) -> Either[ProcessException, str]:  #270 (line in Coconut source)
    if _is_path(name):  #271 (line in Coconut source)
        return _coconut_tail_call_of(_found_at)(_executables(pc, name), ExecutableNotFoundAt(name))  #272 (line in Coconut source)
    return _coconut_tail_call_of(_found_at)((  #273 (line in Coconut source)
            path  #275 (line in Coconut source)
            for directory in pc.pcPath  #276 (line in Coconut source)
            for path in _executables(pc, _os.path.join(directory, name))),  #277 (line in Coconut source)
        ExecutableNotFound(name, tuple(pc.pcPath)))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_in)  #270 (line in Coconut source)


@do  #283 (line in Coconut source)
@_coconut_lazy_annotated  #284 (line in Coconut source)
async def _find(pc: ProcessContext, name: str) -> IO[Either[ProcessException, str]]:  #284 (line in Coconut source)
    known = await readIORef(pc.pcExeCache)  #285 (line in Coconut source)
    if name in known:  #286 (line in Coconut source)
        return pure(known[name])  #287 (line in Coconut source)
    found = await IO(lambda: _find_in(pc, name))  #288 (line in Coconut source)
    if not _is_path(name):  #289 (line in Coconut source)
        await atomicModifyIORef(  #290 (line in Coconut source)
            pc.pcExeCache, lambda cache: (frozendict({**cache, name: found}), ()))  #291 (line in Coconut source)
    return pure(found)  #293 (line in Coconut source)



@_coconut_tco  #296 (line in Coconut source)
def findExecutable(name: str) -> T.Any:  #296 (line in Coconut source)
    """
    findExecutable :: (MonadIO m, MonadReader env m, HasProcessContext env) => String -> m (Either ProcessException FilePath)
    -- the absolute path of a program (or of a path to one)
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(view(processContextL).__bind__)(lambda pc: liftIO(_find(pc, name)))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findExecutable)  #296 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def doesExecutableExist(name: str) -> T.Any:  #304 (line in Coconut source)
    """
    doesExecutableExist :: (MonadIO m, MonadReader env m, HasProcessContext env) => String -> m Bool
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(findExecutable(name).__fmap__)(_coconut_complex_partial(isinstance, {1: Right}, 2, ()))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesExecutableExist)  #304 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def augmentPath(dirs: _coconut.typing.Sequence[str], path: Maybe[str]) -> Either[ProcessException, str]:  #311 (line in Coconut source)
    """
    augmentPath :: [FilePath] -> Maybe Text -> Either ProcessException Text
    -- directories, in front of a PATH
    """  #315 (line in Coconut source)
    _coconut_where_illegal_0 = [d for d in dirs if _os.pathsep in d]  #320 (line in Coconut source)


    if _coconut_where_illegal_0:  #316 (line in Coconut source)
        return _coconut_tail_call_of(Left)(PathsInvalidInPath(_coconut_where_illegal_0))  #316 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_os.pathsep.join([  #316 (line in Coconut source)
        *map(dropTrailingPathSeparator, dirs),  #317 (line in Coconut source)
        *([path.x,] if (isinstance)(path, Just) else [])]))  #318 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(augmentPath)  #311 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def augmentPathMap_(  #323 (line in Coconut source)
    name: str,  #324 (line in Coconut source)
    dirs: _coconut.typing.Sequence[str],  #325 (line in Coconut source)
    env: EnvVars  #326 (line in Coconut source)
    ) -> Either[ProcessException, EnvVars]:  #327 (line in Coconut source)
    """
    augmentPathMap' :: Text -> [FilePath] -> EnvVars -> Either ProcessException EnvVars
    """  #330 (line in Coconut source)
    _coconut_where_variables_1 = _normalized(env)  #334 (line in Coconut source)


    return _coconut_tail_call_of(augmentPath(dirs, Just(_coconut_where_variables_1[name]) if name in _coconut_where_variables_1 else nothing).__fmap__)(  #331 (line in Coconut source)
        lambda path: frozendict({**_coconut_where_variables_1, name: path}))  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(augmentPathMap_)  #323 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def augmentPathMap(dirs: _coconut.typing.Sequence[str], env: EnvVars) -> Either[ProcessException, EnvVars]:  #337 (line in Coconut source)
    """
    augmentPathMap :: [FilePath] -> EnvVars -> Either ProcessException EnvVars
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(augmentPathMap_)("PATH", dirs, env)  #341 (line in Coconut source)


# Running programs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(augmentPathMap)  #337 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def showProcessArgDebug(arg: str) -> str:  #347 (line in Coconut source)
    """
    showProcessArgDebug :: String -> Text
    -- an argument, in quotes if it needs them
    """  #351 (line in Coconut source)
    if not arg or " " in arg or '"' in arg:  #352 (line in Coconut source)
        return _coconut_tail_call_of(show)(arg)  #352 (line in Coconut source)
    return arg  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showProcessArgDebug)  #347 (line in Coconut source)


@do  #355 (line in Coconut source)
@_coconut_lazy_annotated  #356 (line in Coconut source)
async def _prepare(pc: ProcessContext, name: str) -> IO[str]:  #356 (line in Coconut source)
    """The path of a program, with its working directory made if it isn't there."""  #357 (line in Coconut source)
    _coconut_case_match_to_0 = await _find(pc, name)  #358 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #359 (line in Coconut source)
    if TYPE_CHECKING:  #359 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #359 (line in Coconut source)
        _coconut_match_set_name_e = _coconut.unmatched  #359 (line in Coconut source)
        e = _coconut.unmatched  #359 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #359 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #359 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #359 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_0[0]  #359 (line in Coconut source)
            _coconut_case_match_check_0 = True  #359 (line in Coconut source)
    if _coconut_case_match_check_0:  #359 (line in Coconut source)
        e = _coconut_match_set_name_e  #359 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #359 (line in Coconut source)
        return throwIO(e)  #360 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #361 (line in Coconut source)
        if TYPE_CHECKING:  #361 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #361 (line in Coconut source)
            _coconut_match_set_name_path = _coconut.unmatched  #361 (line in Coconut source)
            path = _coconut.unmatched  #361 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #361 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #361 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #361 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_1[0]  #361 (line in Coconut source)
                _coconut_case_match_check_0 = True  #361 (line in Coconut source)
        if _coconut_case_match_check_0:  #361 (line in Coconut source)
            path = _coconut_match_set_name_path  #361 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #361 (line in Coconut source)
            await IO(  #362 (line in Coconut source)
                lambda: _os.makedirs(  #363 (line in Coconut source)
                    pc.pcWorkingDir.x, exist_ok=True  #364 (line in Coconut source)
                ) if (isinstance)(pc.pcWorkingDir, Just) else ())  #365 (line in Coconut source)
            return pure(path)  #367 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #358 (line in Coconut source)
        if TYPE_CHECKING:  #358 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #358 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #358 (line in Coconut source)
                _coconut.match_already_handled()  #358 (line in Coconut source)
            else:  #358 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #358 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #358 (line in Coconut source)


@do  #370 (line in Coconut source)
@_coconut_lazy_annotated  #371 (line in Coconut source)
async def _timed(directory: Maybe[str], command: str, inner: T.Any) -> T.Any:  #371 (line in Coconut source)
    """Logs a command, and how long it takes to do inner, which runs it."""  #372 (line in Coconut source)
    await logDebug(  #373 (line in Coconut source)
        f"Run process{f' within {directory.x}' if (isinstance)(directory, Just) else ''}: {command}")  #374 (line in Coconut source)
    start = await getMonotonicTime  #376 (line in Coconut source)
    result = await inner  #377 (line in Coconut source)
    end = await getMonotonicTime  #378 (line in Coconut source)
    use_color = await view(logFuncUseColorL)  #379 (line in Coconut source)
    accent = await view(logFuncAccentColorsL)  #380 (line in Coconut source)
    took = f"{round((end - start) * 1000)}ms"  #381 (line in Coconut source)
    await logDebug(  #382 (line in Coconut source)
        f"Process finished in {accent(0) + took + _reset if use_color else took}: {command}")  #383 (line in Coconut source)
    return pure(result)  #385 (line in Coconut source)



_reset = "\x1b[0m"  #388 (line in Coconut source)


def _command(path: str, args: _coconut.typing.Sequence[str]) -> str:  #391 (line in Coconut source)
    return " ".join(  #391 (line in Coconut source)
        [path, *map(showProcessArgDebug, args)])  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command)  #391 (line in Coconut source)


@do  #396 (line in Coconut source)
@_coconut_lazy_annotated  #397 (line in Coconut source)
async def proc(  #397 (line in Coconut source)
    name: str,  #398 (line in Coconut source)
    args: _coconut.typing.Sequence[str],  #399 (line in Coconut source)
    inner: _coconut.typing.Callable[[ProcessConfig[Unit, Unit, Unit]], T.Any]  #400 (line in Coconut source)
    ) -> T.Any:  #401 (line in Coconut source)
    """
    proc :: (HasProcessContext env, HasLogFunc env, MonadReader env m, MonadIO m, HasCallStack) => FilePath -> [String] -> (ProcessConfig () () () -> m a) -> m a
    -- gives a function the configuration that runs a program with arguments,
    --  in the working directory and with the variables of the environment
    """  #406 (line in Coconut source)
    pc = await view(processContextL)  #407 (line in Coconut source)
    path = await liftIO(_prepare(pc, name))  #408 (line in Coconut source)
    config = _P.setEnv(pc.pcEnvVars, _P.proc(path, args))  #409 (line in Coconut source)
    return _timed(  #410 (line in Coconut source)
        pc.pcWorkingDir,  #411 (line in Coconut source)
        _command(path, args),  #412 (line in Coconut source)
        inner(  #413 (line in Coconut source)
            _P.setWorkingDir(pc.pcWorkingDir.x, config)  #414 (line in Coconut source)
            if (isinstance)(pc.pcWorkingDir, Just)  #415 (line in Coconut source)
            else config))  #416 (line in Coconut source)


# (the functions that run them, in any monad that they work in)

startProcess = lifted(_P.startProcess)  #422 (line in Coconut source)
stopProcess = lifted(_P.stopProcess)  #423 (line in Coconut source)
withProcessWait = unlifted(_P.withProcessWait, 1)  #424 (line in Coconut source)
withProcessWait_ = unlifted(_P.withProcessWait_, 1)  #425 (line in Coconut source)
withProcessTerm = unlifted(_P.withProcessTerm, 1)  #426 (line in Coconut source)
withProcessTerm_ = unlifted(_P.withProcessTerm_, 1)  #427 (line in Coconut source)
withProcess = withProcessTerm  #428 (line in Coconut source)
withProcess_ = withProcessTerm_  #429 (line in Coconut source)
runProcess = lifted(_P.runProcess)  #430 (line in Coconut source)
runProcess_ = lifted(_P.runProcess_)  #431 (line in Coconut source)
readProcess = lifted(_P.readProcess)  #432 (line in Coconut source)
readProcess_ = lifted(_P.readProcess_)  #433 (line in Coconut source)
readProcessStdout = lifted(_P.readProcessStdout)  #434 (line in Coconut source)
readProcessStdout_ = lifted(_P.readProcessStdout_)  #435 (line in Coconut source)
readProcessStderr = lifted(_P.readProcessStderr)  #436 (line in Coconut source)
readProcessStderr_ = lifted(_P.readProcessStderr_)  #437 (line in Coconut source)
waitExitCode = lifted(_P.waitExitCode)  #438 (line in Coconut source)
getExitCode = lifted(_P.getExitCode)  #439 (line in Coconut source)
checkExitCode = lifted(_P.checkExitCode)  #440 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def execSpawn(name: str, args: _coconut.typing.Sequence[str]) -> T.Any:  #443 (line in Coconut source)
    """
    execSpawn :: (HasProcessContext env, HasLogFunc env) => String -> [String] -> RIO env a
    -- runs a program with this one's input, and then exits as it did
    """  #447 (line in Coconut source)
    return _coconut_tail_call_of(liftIO(IO(_flush_all)).__bind__)(  #448 (line in Coconut source)
        lambda _: proc(name, args, _coconut_base_compose(_coconut_partial(setStdin, inherit), (runProcess, 0, False))).__bind__(_coconut_base_compose(  #449 (line in Coconut source)
            exitWith, (liftIO, 0, False))))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execSpawn)  #443 (line in Coconut source)


def _flush_all() -> None:  #455 (line in Coconut source)
    """Writes what this program has printed, so that it comes before what another one does."""  #456 (line in Coconut source)
    _sys.stdout.flush()  #457 (line in Coconut source)
    _sys.stderr.flush()  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flush_all)  #455 (line in Coconut source)


def _replace_with(  #461 (line in Coconut source)
    directory: Maybe[str],  #462 (line in Coconut source)
    path: str,  #463 (line in Coconut source)
    args: _coconut.typing.Sequence[str],  #464 (line in Coconut source)
    env: EnvVars  #465 (line in Coconut source)
    ) -> T.NoReturn:  #466 (line in Coconut source)
    if (isinstance)(directory, Just):  #467 (line in Coconut source)
        _os.chdir(directory.x)  #468 (line in Coconut source)
    _flush_all()  #469 (line in Coconut source)
    _os.execve(path, [path, *args], dict(env))  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replace_with)  #461 (line in Coconut source)


@do  #473 (line in Coconut source)
@_coconut_lazy_annotated  #474 (line in Coconut source)
async def _exec(name: str, args: _coconut.typing.Sequence[str]) -> T.Any:  #474 (line in Coconut source)
    pc = await view(processContextL)  #475 (line in Coconut source)
    path = await liftIO(_prepare(pc, name))  #476 (line in Coconut source)
    return _timed(  #477 (line in Coconut source)
        pc.pcWorkingDir,  #478 (line in Coconut source)
        _command(path, args),  #479 (line in Coconut source)
        liftIO(IO(lambda: _replace_with(pc.pcWorkingDir, path, args, pc.pcEnvVars))))  #480 (line in Coconut source)


#: exec :: (HasProcessContext env, HasLogFunc env) => String -> [String] -> RIO env b
#: -- replaces this program with another one (or on Windows, execSpawn)

exec: _coconut.typing.Callable[[str, _coconut.typing.Sequence[str]], T.Any] = execSpawn if _windows else _exec  #486 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #486 (line in Coconut source)


class LoggedProcessContext(_coconut.NamedTuple("LoggedProcessContext", [("context", 'ProcessContext'), ("log", 'LogFunc')])):  #489 (line in Coconut source)
    """
    data LoggedProcessContext = LoggedProcessContext ProcessContext LogFunc
    """  #492 (line in Coconut source)


    __slots__ = ()  #489 (line in Coconut source)
    _coconut_is_data = True  #489 (line in Coconut source)
    __match_args__ = ('context', 'log')  #489 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #489 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #489 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #489 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #489 (line in Coconut source)
    def __eq__(self, other):  #489 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #489 (line in Coconut source)
    def __hash__(self):  #489 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #489 (line in Coconut source)
    if not TYPE_CHECKING:  #489 (line in Coconut source)
        context: ProcessContext  #489 (line in Coconut source)
        log: LogFunc  #489 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #489 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #489 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #489 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #489 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #489 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (context, log,) = _coconut.data_field_getters(2)  #489 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #489 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('context', 'log'))  #489 (line in Coconut source)

@_coconut_tco  #495 (line in Coconut source)
def withProcessContextNoLogging(inner: RIO[LoggedProcessContext, T.Any]) -> T.Any:  #495 (line in Coconut source)
    """
    withProcessContextNoLogging :: MonadIO m => RIO LoggedProcessContext a -> m a
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(mkDefaultProcessContext.__bind__)(  #499 (line in Coconut source)
        lambda pc: liftIO(runRIO(LoggedProcessContext(pc, LogFunc.__mempty__()), inner)))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessContextNoLogging)  #495 (line in Coconut source)


__all__ = [  #504 (line in Coconut source)
    "ProcessException",  #505 (line in Coconut source)
    "NoPathFound",  #506 (line in Coconut source)
    "ExecutableNotFound",  #507 (line in Coconut source)
    "ExecutableNotFoundAt",  #508 (line in Coconut source)
    "PathsInvalidInPath",  #509 (line in Coconut source)
    "ProcessContext",  #510 (line in Coconut source)
    "mkProcessContext",  #511 (line in Coconut source)
    "mkDefaultProcessContext",  #512 (line in Coconut source)
    "processContextL",  #513 (line in Coconut source)
    "workingDirL",  #514 (line in Coconut source)
    "envVarsL",  #515 (line in Coconut source)
    "envVarsStringsL",  #516 (line in Coconut source)
    "exeSearchPathL",  #517 (line in Coconut source)
    "exeExtensions",  #518 (line in Coconut source)
    "resetExeCache",  #519 (line in Coconut source)
    "modifyEnvVars",  #520 (line in Coconut source)
    "withModifyEnvVars",  #521 (line in Coconut source)
    "lookupEnvFromContext",  #522 (line in Coconut source)
    "withWorkingDir",  #523 (line in Coconut source)
    "findExecutable",  #524 (line in Coconut source)
    "doesExecutableExist",  #525 (line in Coconut source)
    "augmentPath",  #526 (line in Coconut source)
    "augmentPathMap_",  #527 (line in Coconut source)
    "augmentPathMap",  #528 (line in Coconut source)
    "showProcessArgDebug",  #529 (line in Coconut source)
    "proc",  #530 (line in Coconut source)
    "startProcess",  #531 (line in Coconut source)
    "stopProcess",  #532 (line in Coconut source)
    "withProcessWait",  #533 (line in Coconut source)
    "withProcessWait_",  #534 (line in Coconut source)
    "withProcessTerm",  #535 (line in Coconut source)
    "withProcessTerm_",  #536 (line in Coconut source)
    "withProcess",  #537 (line in Coconut source)
    "withProcess_",  #538 (line in Coconut source)
    "runProcess",  #539 (line in Coconut source)
    "runProcess_",  #540 (line in Coconut source)
    "readProcess",  #541 (line in Coconut source)
    "readProcess_",  #542 (line in Coconut source)
    "readProcessStdout",  #543 (line in Coconut source)
    "readProcessStdout_",  #544 (line in Coconut source)
    "readProcessStderr",  #545 (line in Coconut source)
    "readProcessStderr_",  #546 (line in Coconut source)
    "waitExitCode",  #547 (line in Coconut source)
    "getExitCode",  #548 (line in Coconut source)
    "checkExitCode",  #549 (line in Coconut source)
    "execSpawn",  #550 (line in Coconut source)
    "exec",  #551 (line in Coconut source)
    "LoggedProcessContext",  #552 (line in Coconut source)
    "withProcessContextNoLogging",  #553 (line in Coconut source)
    "waitExitCodeSTM",  #554 (line in Coconut source)
    "useHandleOpen",  #555 (line in Coconut source)
    "useHandleClose",  #556 (line in Coconut source)
    "unsafeProcessHandle",  #557 (line in Coconut source)
    "setStdout",  #558 (line in Coconut source)
    "setStderr",  #559 (line in Coconut source)
    "setNewSession",  #560 (line in Coconut source)
    "setCreateGroup",  #561 (line in Coconut source)
    "setCloseFds",  #562 (line in Coconut source)
    "setChildUser",  #563 (line in Coconut source)
    "setChildGroup",  #564 (line in Coconut source)
    "mkStreamSpec",  #565 (line in Coconut source)
    "getStdout",  #566 (line in Coconut source)
    "getStdin",  #567 (line in Coconut source)
    "getStderr",  #568 (line in Coconut source)
    "getExitCodeSTM",  #569 (line in Coconut source)
    "createPipe",  #570 (line in Coconut source)
    "closed",  #571 (line in Coconut source)
    "checkExitCodeSTM",  #572 (line in Coconut source)
    "byteStringOutput",  #573 (line in Coconut source)
    "byteStringInput",  #574 (line in Coconut source)
    "StreamSpec",  #575 (line in Coconut source)
    "Process",  #576 (line in Coconut source)
    "ExitCodeException",  #577 (line in Coconut source)
    "ByteStringOutputException"]  #578 (line in Coconut source)
