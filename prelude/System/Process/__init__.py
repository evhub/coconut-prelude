#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7bd340a2

# Compiled with Coconut version 3.4.0-post_dev28
# This file was compiled from ../../../prelude-source/System/Process/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Process: running external commands (as in Haskell's process
package), on top of Python's subprocess. Pipes are ordinary text-mode
Handles, so System.IO's hGetContents, hPutStr, and hClose work on them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev28', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
import os as _os  #8 (line in Coconut source)
import signal as _signal  #9 (line in Coconut source)
import subprocess as _subprocess  #10 (line in Coconut source)
import sys as _sys  #11 (line in Coconut source)

from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.Control.Exception import bracket  #15 (line in Coconut source)
from prelude.System.Exit import ExitCode  #16 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #16 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #16 (line in Coconut source)


class _coconut_union_CmdSpec(_coconut.union_base):  #19 (line in Coconut source)
    """
    data CmdSpec = ShellCommand String | RawCommand FilePath [String]
    """  #22 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ShellCommand], _coconut.typing.Type[RawCommand]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CmdSpec]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('ShellCommand', 'RawCommand')  #19 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CmdSpec'))(_coconut_union_CmdSpec)  #19 (line in Coconut source)
class ShellCommand(_coconut_union_CmdSpec, _coconut.typing.NamedTuple("ShellCommand", [("command", 'str')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('command',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        command: str  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (command,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('command',))  #23 (line in Coconut source)
class RawCommand(_coconut_union_CmdSpec, _coconut.typing.NamedTuple("RawCommand", [("executable", 'str'), ("args", 'T.Tuple[str, ...]')]), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('executable', 'args')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        executable: str  #24 (line in Coconut source)
        args: T.Tuple[str, ...]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (executable, args,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('executable', 'args'))  #24 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    CmdSpec = ShellCommand | RawCommand  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_CmdSpec.__union_variants__ = (ShellCommand, RawCommand)  #19 (line in Coconut source)
    _coconut_union_CmdSpec.__union__ = _coconut_union_CmdSpec  #19 (line in Coconut source)
    CmdSpec = _coconut_union_CmdSpec  #19 (line in Coconut source)

class _coconut_union_StdStream(_coconut.union_base):  #27 (line in Coconut source)
    """
    data StdStream = Inherit | UseHandle Handle | CreatePipe | NoStream
    """  #30 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Inherit], _coconut.typing.Type[UseHandle], _coconut.typing.Type[CreatePipe], _coconut.typing.Type[NoStream]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StdStream]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('Inherit', 'UseHandle', 'CreatePipe', 'NoStream')  #27 (line in Coconut source)
_coconut.class_named(_coconut_py_str('StdStream'))(_coconut_union_StdStream)  #27 (line in Coconut source)
class Inherit(_coconut_union_StdStream, _coconut.collections.namedtuple("Inherit", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class UseHandle(_coconut_union_StdStream, _coconut.typing.NamedTuple("UseHandle", [("handle", 'T.Any')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('handle',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        handle: T.Any  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handle,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handle',))  #32 (line in Coconut source)
class CreatePipe(_coconut_union_StdStream, _coconut.collections.namedtuple("CreatePipe", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class NoStream(_coconut_union_StdStream, _coconut.collections.namedtuple("NoStream", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)



if TYPE_CHECKING:  #27 (line in Coconut source)
    StdStream = Inherit | UseHandle | CreatePipe | NoStream  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union_StdStream.__union_variants__ = (Inherit, UseHandle, CreatePipe, NoStream)  #27 (line in Coconut source)
    _coconut_union_StdStream.__union__ = _coconut_union_StdStream  #27 (line in Coconut source)
    StdStream = _coconut_union_StdStream  #27 (line in Coconut source)

class CreateProcess(_coconut.typing.NamedTuple("CreateProcess", [("cmdspec", 'CmdSpec'), ("cwd", 'Maybe[str]'), ("env", 'Maybe[T.Any]'), ("std_in", 'StdStream'), ("std_out", 'StdStream'), ("std_err", 'StdStream'), ("close_fds", 'bool'), ("create_group", 'bool'), ("new_session", 'bool'), ("child_group", 'Maybe[int]'), ("child_user", 'Maybe[int]')])):  #37 (line in Coconut source)
    """
    data CreateProcess = CreateProcess {cmdspec, cwd, env, std_in, std_out, std_err, close_fds, create_group, new_session, child_group, child_user}
    -- (Python opens files so that other processes don't get them, whether or
    --  not close_fds is set)
    -- build one with proc or shell, then change fields with _replace, as
    --  in proc("ls", []) ._replace(cwd=Just("/tmp"))
    """  #56 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('cmdspec', 'cwd', 'env', 'std_in', 'std_out', 'std_err', 'close_fds', 'create_group', 'new_session', 'child_group', 'child_user')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        cmdspec: CmdSpec  #37 (line in Coconut source)
        cwd: Maybe[str]  #37 (line in Coconut source)
        env: Maybe[T.Any]  #37 (line in Coconut source)
        std_in: StdStream  #37 (line in Coconut source)
        std_out: StdStream  #37 (line in Coconut source)
        std_err: StdStream  #37 (line in Coconut source)
        close_fds: bool  #37 (line in Coconut source)
        create_group: bool  #37 (line in Coconut source)
        new_session: bool  #37 (line in Coconut source)
        child_group: Maybe[int]  #37 (line in Coconut source)
        child_user: Maybe[int]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cmdspec, cwd, env, std_in, std_out, std_err, close_fds, create_group, new_session, child_group, child_user,) = _coconut.data_field_getters(11)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    def __new__(cls,  #37 (line in Coconut source)
        cmdspec: CmdSpec,  #38 (line in Coconut source)
        cwd: Maybe[str]=nothing,  #39 (line in Coconut source)
        env: Maybe[T.Any]=nothing,  #40 (line in Coconut source)
        std_in: StdStream=Inherit(),  #41 (line in Coconut source)
        std_out: StdStream=Inherit(),  #42 (line in Coconut source)
        std_err: StdStream=Inherit(),  #43 (line in Coconut source)
        close_fds: bool=True,  #44 (line in Coconut source)
        create_group: bool=False,  #45 (line in Coconut source)
        new_session: bool=False,  #46 (line in Coconut source)
        child_group: Maybe[int]=nothing,  #47 (line in Coconut source)
        child_user: Maybe[int]=nothing):  #48 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cmdspec, cwd, env, std_in, std_out, std_err, close_fds, create_group, new_session, child_group, child_user))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7], 9: __new__.__defaults__[8], 10: __new__.__defaults__[9]}  #37 (line in Coconut source)
        _field_defaults = {"cwd": __new__.__defaults__[0], "env": __new__.__defaults__[1], "std_in": __new__.__defaults__[2], "std_out": __new__.__defaults__[3], "std_err": __new__.__defaults__[4], "close_fds": __new__.__defaults__[5], "create_group": __new__.__defaults__[6], "new_session": __new__.__defaults__[7], "child_group": __new__.__defaults__[8], "child_user": __new__.__defaults__[9]}  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cmdspec', 'cwd', 'env', 'std_in', 'std_out', 'std_err', 'close_fds', 'create_group', 'new_session', 'child_group', 'child_user'))  #37 (line in Coconut source)

def proc(executable: str, args: _coconut.typing.Iterable[str]) -> CreateProcess:  #59 (line in Coconut source)
    """
    proc :: FilePath -> [String] -> CreateProcess
    """  #62 (line in Coconut source)
    return CreateProcess(RawCommand(executable, tuple(args)))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proc)  #59 (line in Coconut source)


def shell(command: str) -> CreateProcess:  #66 (line in Coconut source)
    """
    shell :: String -> CreateProcess
    -- runs command with the system shell
    """  #70 (line in Coconut source)
    return CreateProcess(ShellCommand(command))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shell)  #66 (line in Coconut source)


class ProcessHandle(_coconut.typing.NamedTuple("ProcessHandle", [("popen", '_subprocess.Popen')])):  #74 (line in Coconut source)
    """
    data ProcessHandle
    -- a running (or finished) process
    """  #78 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('popen',)  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        popen: _subprocess.Popen  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (popen,) = _coconut.data_field_getters(1)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

    def __repr__(self) -> str:  #79 (line in Coconut source)
        return "<ProcessHandle " + str(self.popen.pid) + ">"  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('popen',))  #79 (line in Coconut source)

def _from_maybe(m: Maybe) -> T.Any:  #82 (line in Coconut source)
    return m.x if (isinstance)(m, Just) else None  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_maybe)  #82 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    def _stream(s: StdStream) -> T.Any:  #86 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #86 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(s: StdStream) -> None:  #86 (line in Coconut source)
        if _coconut.isinstance(s, UseHandle) or _coconut.isinstance(s, CreatePipe) or _coconut.isinstance(s, NoStream) or _coconut.isinstance(s, Inherit):  #86 (line in Coconut source)
            pass  #86 (line in Coconut source)
        else:  #86 (line in Coconut source)
            _coconut.match_must_be_total(s)  #86 (line in Coconut source)

else:  #86 (line in Coconut source)
    @_coconut_match_params('1 s', {"s": 'StdStream', "return": 'T.Any'})  #86 (line in Coconut source)
    def _stream(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #86 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #88 (line in Coconut source)
                handle = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, UseHandle):  #88 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is UseHandle and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, UseHandle, 'UseHandle', 1)  #88 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_handle = _coconut_match_temp_1[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #88 (line in Coconut source)

                return handle  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, CreatePipe):  #89 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is CreatePipe and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, CreatePipe, 'CreatePipe', 0)  #89 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)

                return _subprocess.PIPE  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NoStream):  #90 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is NoStream and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, NoStream, 'NoStream', 0)  #90 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)

                return _subprocess.DEVNULL  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Inherit):  #91 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Inherit and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Inherit, 'Inherit', 0)  #91 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)

                return None  #91 (line in Coconut source)



        if _coconut_match_check_0 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stream:', _coconut_match_args)  #86 (line in Coconut source)




if TYPE_CHECKING:  #94 (line in Coconut source)
    def _command(spec: CmdSpec) -> _coconut.typing.Union[str, T.List[str]]:  #94 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #94 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(spec: CmdSpec) -> None:  #94 (line in Coconut source)
        if _coconut.isinstance(spec, ShellCommand) or _coconut.isinstance(spec, RawCommand):  #94 (line in Coconut source)
            pass  #94 (line in Coconut source)
        else:  #94 (line in Coconut source)
            _coconut.match_must_be_total(spec)  #94 (line in Coconut source)

else:  #94 (line in Coconut source)
    @_coconut_match_params('1 spec', {"spec": 'CmdSpec', "return": '_coconut.typing.Union[str, T.List[str]]'})  #94 (line in Coconut source)
    def _command(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #94 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        if not _coconut_match_check_1:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_match_set_name_command = _coconut_sentinel  #96 (line in Coconut source)
                command = _coconut_sentinel  #96 (line in Coconut source)
            if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ShellCommand):  #96 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ShellCommand and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, ShellCommand, 'ShellCommand', 1)  #96 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_command = _coconut_match_temp_9[0]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                command = _coconut_match_set_name_command  #96 (line in Coconut source)

                return command  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #97 (line in Coconut source)
                _coconut_match_set_name_executable = _coconut_sentinel  #97 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #97 (line in Coconut source)
                executable = _coconut_sentinel  #97 (line in Coconut source)
                args = _coconut_sentinel  #97 (line in Coconut source)
            if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, RawCommand):  #97 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is RawCommand and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, RawCommand, 'RawCommand', 2)  #97 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_executable = _coconut_match_temp_11[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_11[1]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                executable = _coconut_match_set_name_executable  #97 (line in Coconut source)
                args = _coconut_match_set_name_args  #97 (line in Coconut source)

                return [executable, *args]  #97 (line in Coconut source)



        if _coconut_match_check_1 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _command:', _coconut_match_args)  #94 (line in Coconut source)




def _new_group() -> T.Dict[str, T.Any]:  #100 (line in Coconut source)
    return ({"creationflags": getattr(_subprocess, "CREATE_NEW_PROCESS_GROUP")} if _os.name == "nt"  #101 (line in Coconut source)
        else {"process_group": 0} if _sys.version_info >= (3, 11)  #102 (line in Coconut source)
        else {"preexec_fn": _os.setpgrp})  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_group)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _popen(cp: CreateProcess, **kwargs: T.Any) -> _subprocess.Popen:  #107 (line in Coconut source)
    return _coconut_tail_call_of(_subprocess.Popen)(  #108 (line in Coconut source)
        _command(cp.cmdspec),  #109 (line in Coconut source)
        shell=(isinstance)(cp.cmdspec, ShellCommand),  #110 (line in Coconut source)
        cwd=_from_maybe(cp.cwd),  #111 (line in Coconut source)
        env=((lambda e: None if e is None else dict(e)))(_from_maybe(cp.env)),  #112 (line in Coconut source)
        text=True,  #113 (line in Coconut source)
        close_fds=cp.close_fds,  #114 (line in Coconut source)
        start_new_session=cp.new_session,  #115 (line in Coconut source)
        **(_new_group() if cp.create_group else {}),  #116 (line in Coconut source)
        **({"group": cp.child_group.x} if (isinstance)(cp.child_group, Just) else {}),  #117 (line in Coconut source)
        **({"user": cp.child_user.x} if (isinstance)(cp.child_user, Just) else {}),  #118 (line in Coconut source)
        **({"stdin": _stream(cp.std_in), "stdout": _stream(cp.std_out), "stderr": _stream(cp.std_err)} | kwargs))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_popen)  #107 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _maybe_pipe(pipe: T.Any) -> Maybe:  #123 (line in Coconut source)
    if pipe is None:  #124 (line in Coconut source)
        return nothing  #124 (line in Coconut source)
    return _coconut_tail_call_of(Just)(pipe)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_pipe)  #123 (line in Coconut source)


def _create_process(cp: CreateProcess) -> (_coconut.typing.Tuple[Maybe, Maybe, Maybe, ProcessHandle]):  #127 (line in Coconut source)
    _coconut_where_p_0 = _popen(cp)  #129 (line in Coconut source)


    return (_maybe_pipe(_coconut_where_p_0.stdin), _maybe_pipe(_coconut_where_p_0.stdout), _maybe_pipe(_coconut_where_p_0.stderr), ProcessHandle(_coconut_where_p_0))  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_create_process)  #127 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def createProcess(cp: CreateProcess) -> IO[(_coconut.typing.Tuple[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle])]:  #132 (line in Coconut source)
    """
    createProcess :: CreateProcess -> IO (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle)
    -- starts the process; each Handle is Just for a stream that's a CreatePipe
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _create_process(cp))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createProcess)  #132 (line in Coconut source)


def _cleanup(handles: (_coconut.typing.Tuple[Maybe, Maybe, Maybe, ProcessHandle])) -> (_coconut.typing.Tuple[()]):  #140 (line in Coconut source)
    consume((h.x.close() for h in handles[:3] if (isinstance)(h, Just)))  #141 (line in Coconut source)
    popen = handles[3].popen  #142 (line in Coconut source)
    if popen.poll() is None:  #143 (line in Coconut source)
        popen.terminate()  #144 (line in Coconut source)
        popen.wait()  #145 (line in Coconut source)
    return ()  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cleanup)  #140 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def cleanupProcess(handles: (_coconut.typing.Tuple[Maybe, Maybe, Maybe, ProcessHandle])) -> IO[Unit]:  #149 (line in Coconut source)
    """
    cleanupProcess :: (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle) -> IO ()
    -- closes the pipes and terminates the process if it's still running
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _cleanup(handles))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cleanupProcess)  #149 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def withCreateProcess(  #157 (line in Coconut source)
    cp: CreateProcess, action: _coconut.typing.Callable[[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle], IO[_coconut_typevar_R_0]]  #158 (line in Coconut source)
    ) -> IO[_coconut_typevar_R_0]:  #159 (line in Coconut source)
    """
    withCreateProcess :: CreateProcess -> (Maybe Handle -> Maybe Handle -> Maybe Handle -> ProcessHandle -> IO a) -> IO a
    -- runs action on a new process, cleaning it up afterwards (even if
    --  action raises)
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(createProcess(cp), cleanupProcess, lambda handles: action(*handles))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCreateProcess)  #157 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def createProcess_(  #168 (line in Coconut source)
    name: str, cp: CreateProcess  #169 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle])]:  #170 (line in Coconut source)
    """
    createProcess_ :: String -> CreateProcess -> IO (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle)
    -- createProcess, with the name of the function that's calling it
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(createProcess)(cp)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createProcess_)  #168 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def runProcess(  #178 (line in Coconut source)
    executable: str,  #179 (line in Coconut source)
    args: _coconut.typing.Iterable[str],  #180 (line in Coconut source)
    cwd: Maybe[str],  #181 (line in Coconut source)
    env: Maybe[T.Any],  #182 (line in Coconut source)
    std_in: Maybe[T.Any],  #183 (line in Coconut source)
    std_out: Maybe[T.Any],  #184 (line in Coconut source)
    std_err: Maybe[T.Any],  #185 (line in Coconut source)
    ) -> IO[ProcessHandle]:  #186 (line in Coconut source)
    """
    runProcess :: FilePath -> [String] -> Maybe FilePath -> Maybe [(String, String)] -> Maybe Handle -> Maybe Handle -> Maybe Handle -> IO ProcessHandle
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ProcessHandle(_popen(  #190 (line in Coconut source)
        proc(executable, args)._replace(  #191 (line in Coconut source)
            cwd=cwd, env=env, std_in=_given(std_in), std_out=_given(std_out), std_err=_given(std_err)))))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProcess)  #178 (line in Coconut source)


def _given(handle: Maybe[T.Any]) -> StdStream:  #197 (line in Coconut source)
    return UseHandle(handle.x) if (isinstance)(handle, Just) else Inherit()  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_given)  #197 (line in Coconut source)


def _interactive(cp: CreateProcess) -> (_coconut.typing.Tuple[T.Any, T.Any, T.Any, ProcessHandle]):  #201 (line in Coconut source)
    _coconut_where_p_1 = _popen(cp._replace(std_in=CreatePipe(), std_out=CreatePipe(), std_err=CreatePipe()))  #203 (line in Coconut source)


    return (_coconut_where_p_1.stdin, _coconut_where_p_1.stdout, _coconut_where_p_1.stderr, ProcessHandle(_coconut_where_p_1))  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interactive)  #201 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def runInteractiveProcess(  #206 (line in Coconut source)
    executable: str, args: _coconut.typing.Iterable[str], cwd: Maybe[str], env: Maybe[T.Any]  #207 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[T.Any, T.Any, T.Any, ProcessHandle])]:  #208 (line in Coconut source)
    """
    runInteractiveProcess :: FilePath -> [String] -> Maybe FilePath -> Maybe [(String, String)] -> IO (Handle, Handle, Handle, ProcessHandle)
    -- starts a process with pipes to its input, output, and error output
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _interactive(proc(executable, args)._replace(cwd=cwd, env=env)))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInteractiveProcess)  #206 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def runInteractiveCommand(command: str) -> IO[(_coconut.typing.Tuple[T.Any, T.Any, T.Any, ProcessHandle])]:  #216 (line in Coconut source)
    """
    runInteractiveCommand :: String -> IO (Handle, Handle, Handle, ProcessHandle)
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _interactive(shell(command)))  #220 (line in Coconut source)


#: createPipeFd :: IO (FD, FD)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInteractiveCommand)  #216 (line in Coconut source)


createPipeFd: IO[(_coconut.typing.Tuple[int, int])] = IO(_os.pipe)  #224 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #224 (line in Coconut source)

#: createPipe :: IO (Handle, Handle)
#: -- a new pipe's (read end, write end)
if TYPE_CHECKING:  #228 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((open(r), open(w, "w"))) for [r, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #228 (line in Coconut source)
else:  #228 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #228 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
        _coconut_match_check_2 = False  #228 (line in Coconut source)
        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #228 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #228 (line in Coconut source)
            r = _coconut_sentinel  #228 (line in Coconut source)
            w = _coconut_sentinel  #228 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
        if _coconut_match_args_len == 1:  #228 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[0]  #228 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #228 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_12[0]  #228 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_12[1]  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_2 = True  #228 (line in Coconut source)
        if _coconut_match_check_2:  #228 (line in Coconut source)
            r = _coconut_match_set_name_r  #228 (line in Coconut source)
            w = _coconut_match_set_name_w  #228 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #228 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'createPipe: IO[(T.Any; T.Any)] = createPipeFd.__fmap__(def ((r, w)) => (open(r), open(w, "w")))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)
        if _coconut_match_check_2 is False:  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('createPipe: IO[(T.Any; T.Any)] = createPipeFd.__fmap__(def ((r, w)) => (open(r), open(w, "w")))', _coconut_match_args)  #228 (line in Coconut source)
        return (open(r), open(w, "w"))  #228 (line in Coconut source)

createPipe: IO[(_coconut.typing.Tuple[T.Any, T.Any])] = createPipeFd.__fmap__(((lambda _coconut_lambda_arg_0: ([((open(r), open(w, "w"))) for [r, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def spawnProcess(executable: str, args: _coconut.typing.Iterable[str]) -> IO[ProcessHandle]:  #231 (line in Coconut source)
    """
    spawnProcess :: FilePath -> [String] -> IO ProcessHandle
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ProcessHandle(_popen(proc(executable, args))))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnProcess)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def spawnCommand(command: str) -> IO[ProcessHandle]:  #238 (line in Coconut source)
    """
    spawnCommand :: String -> IO ProcessHandle
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ProcessHandle(_popen(shell(command))))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnCommand)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _exit_code(code: int) -> ExitCode:  #245 (line in Coconut source)
    if code == 0:  #246 (line in Coconut source)
        return _coconut_tail_call_of(ExitSuccess)()  #246 (line in Coconut source)
    return _coconut_tail_call_of(ExitFailure)(code)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exit_code)  #245 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def waitForProcess(ph: ProcessHandle) -> IO[ExitCode]:  #249 (line in Coconut source)
    """
    waitForProcess :: ProcessHandle -> IO ExitCode
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _exit_code(ph.popen.wait()))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitForProcess)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def getProcessExitCode(ph: ProcessHandle) -> IO[Maybe[ExitCode]]:  #256 (line in Coconut source)
    """
    getProcessExitCode :: ProcessHandle -> IO (Maybe ExitCode)
    -- Nothing while the process is still running
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ((lambda code: nothing if code is None else Just(_exit_code(code))))(ph.popen.poll()))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getProcessExitCode)  #256 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def terminateProcess(ph: ProcessHandle) -> IO[Unit]:  #264 (line in Coconut source)
    """
    terminateProcess :: ProcessHandle -> IO ()
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: ph.popen.terminate()))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(terminateProcess)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def getPid(ph: ProcessHandle) -> IO[Maybe[int]]:  #271 (line in Coconut source)
    """
    getPid :: ProcessHandle -> IO (Maybe Pid)
    -- Nothing once the process has finished
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: nothing if ph.popen.poll() is not None else Just(ph.popen.pid))  #276 (line in Coconut source)


#: getCurrentPid :: IO Pid
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPid)  #271 (line in Coconut source)


getCurrentPid: IO[int] = IO(_os.getpid)  #280 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #280 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def _interrupt_group(popen: _subprocess.Popen) -> None:  #283 (line in Coconut source)
    if _os.name == "nt":  #284 (line in Coconut source)
        return _coconut_tail_call_of(popen.send_signal)(getattr(_signal, "CTRL_BREAK_EVENT"))  #284 (line in Coconut source)
    return _coconut_tail_call_of(_os.killpg)(  #284 (line in Coconut source)
        _os.getpgid(popen.pid), _signal.SIGINT)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interrupt_group)  #283 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def interruptProcessGroupOf(ph: ProcessHandle) -> IO[Unit]:  #289 (line in Coconut source)
    """
    interruptProcessGroupOf :: ProcessHandle -> IO ()
    -- interrupts (with SIGINT) every process in the process's group, which is
    --  this process's group too unless it was started with create_group
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := _interrupt_group(ph.popen)) is None else __coconut_none_coalesce_0__))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interruptProcessGroupOf)  #289 (line in Coconut source)


def _quote(arg: str) -> str:  #298 (line in Coconut source)
    return arg if arg and all((c.isalnum() or c in "-_.,/" for c in arg)) else "'" + arg.replace("'", "'\\''") + "'"  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quote)  #298 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def showCommandForUser(executable: str, args: _coconut.typing.Iterable[str]) -> str:  #302 (line in Coconut source)
    """
    showCommandForUser :: FilePath -> [String] -> String
    -- the command as it could be typed into a shell
    """  #306 (line in Coconut source)
    if _os.name == "nt":  #307 (line in Coconut source)
        return _coconut_tail_call_of(_subprocess.list2cmdline)([executable, *args])  #307 (line in Coconut source)
    return " ".join(map(_quote, [executable, *args]))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCommandForUser)  #302 (line in Coconut source)


def _describe(cp: CreateProcess) -> str:  #310 (line in Coconut source)
    _coconut_case_match_to_0 = cp.cmdspec  #310 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #311 (line in Coconut source)
    if TYPE_CHECKING:  #311 (line in Coconut source)
        _coconut_match_set_name_command = _coconut_sentinel  #311 (line in Coconut source)
        command = _coconut_sentinel  #311 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, ShellCommand):  #311 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ShellCommand and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ShellCommand, 'ShellCommand', 1)  #311 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #311 (line in Coconut source)
            _coconut_match_set_name_command = _coconut_match_temp_13[0]  #311 (line in Coconut source)
            _coconut_case_match_check_0 = True  #311 (line in Coconut source)
    if _coconut_case_match_check_0:  #311 (line in Coconut source)
        command = _coconut_match_set_name_command  #311 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #311 (line in Coconut source)
        return command  #311 (line in Coconut source)
    if TYPE_CHECKING:  # type: ignore  #312 (line in Coconut source)
        try: assert not _coconut.isinstance(cp.cmdspec, ShellCommand)  # type: ignore  #312 (line in Coconut source)
        finally: pass  # type: ignore  #312 (line in Coconut source)
    return " ".join((cp.cmdspec.executable,) + cp.cmdspec.args)  # type: ignore  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_describe)  #310 (line in Coconut source)


def _run(cp: CreateProcess, stdin: str) -> (_coconut.typing.Tuple[ExitCode, str, str]):  #315 (line in Coconut source)
    _coconut_where_p_2 = _popen(cp, stdin=_subprocess.PIPE, stdout=_subprocess.PIPE, stderr=_subprocess.PIPE)  #317 (line in Coconut source)
    _coconut_where_out_0, _coconut_where_err_0 = _coconut_where_p_2.communicate(stdin)  #318 (line in Coconut source)


    return (_exit_code(_coconut_where_p_2.returncode), _coconut_where_out_0 or "", _coconut_where_err_0 or "")  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #315 (line in Coconut source)


def _check(name: str, cp: CreateProcess, code: ExitCode) -> (_coconut.typing.Tuple[()]):  #321 (line in Coconut source)
    _coconut_match_to_0 = code  #322 (line in Coconut source)
    _coconut_match_check_3 = False  #322 (line in Coconut source)
    if TYPE_CHECKING:  #322 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #322 (line in Coconut source)
        n = _coconut_sentinel  #322 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, ExitFailure):  #322 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_to_0, ExitFailure, 'ExitFailure', 1)  # type: _coconut.matched_fields  #322 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #322 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_14[0]  #322 (line in Coconut source)
            _coconut_match_check_3 = True  #322 (line in Coconut source)
    if _coconut_match_check_3:  #322 (line in Coconut source)
        n = _coconut_match_set_name_n  #322 (line in Coconut source)
    if _coconut_match_check_3:  #322 (line in Coconut source)
        raise OSError(f"{name}: {_describe(cp)} (exit {n}): failed")  #323 (line in Coconut source)
    elif TYPE_CHECKING:  #323 (line in Coconut source)
        try: assert not _coconut.isinstance(code, _coconut.unhandled_data_type(ExitFailure, 1)[0] or ExitFailure)  #323 (line in Coconut source)
        finally: pass  #323 (line in Coconut source)
    return ()  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #321 (line in Coconut source)


def _read(cp: CreateProcess, stdin: str) -> str:  #327 (line in Coconut source)
    _coconut_where_p_3 = _popen(cp, stdin=_subprocess.PIPE, stdout=_subprocess.PIPE)  #329 (line in Coconut source)
    _coconut_where_out_1 = _coconut_where_p_3.communicate(stdin)[0]  #330 (line in Coconut source)


    return ident(_coconut_where_out_1 or "", side_effect=lambda _: _check("readCreateProcess", cp, _exit_code(_coconut_where_p_3.returncode)))  #328 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #327 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def readCreateProcessWithExitCode(cp: CreateProcess, stdin: str) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #333 (line in Coconut source)
    """
    readCreateProcessWithExitCode :: CreateProcess -> String -> IO (ExitCode, String, String)
    -- runs the process with stdin as its input, returning its exit code,
    --  output, and error output
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run(cp, stdin))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readCreateProcessWithExitCode)  #333 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def readProcessWithExitCode(executable: str, args: _coconut.typing.Iterable[str], stdin: str) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #342 (line in Coconut source)
    """
    readProcessWithExitCode :: FilePath -> [String] -> String -> IO (ExitCode, String, String)
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(readCreateProcessWithExitCode)(proc(executable, args), stdin)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessWithExitCode)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def readCreateProcess(cp: CreateProcess, stdin: str) -> IO[str]:  #349 (line in Coconut source)
    """
    readCreateProcess :: CreateProcess -> String -> IO String
    -- runs the process with stdin as its input, returning its output (its
    --  error output goes wherever std_err says); raises an IOError if it
    --  exits with a failure code
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read(cp, stdin))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readCreateProcess)  #349 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def readProcess(executable: str, args: _coconut.typing.Iterable[str], stdin: str) -> IO[str]:  #359 (line in Coconut source)
    """
    readProcess :: FilePath -> [String] -> String -> IO String
    -- e.g. unIO(readProcess("tr", ["a-z", "A-Z"], "hi")) == "HI"
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(readCreateProcess)(proc(executable, args), stdin)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcess)  #359 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def _call(name: str, cp: CreateProcess) -> (_coconut.typing.Tuple[()]):  #367 (line in Coconut source)
    return _coconut_tail_call_of(_check)(name, cp, _exit_code(_popen(cp).wait()))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #367 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def callCreateProcess(cp: CreateProcess) -> IO[Unit]:  #371 (line in Coconut source)
    """
    callCreateProcess :: CreateProcess -> IO ()
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _call("callCreateProcess", cp))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callCreateProcess)  #371 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def callProcess(executable: str, args: _coconut.typing.Iterable[str]) -> IO[Unit]:  #378 (line in Coconut source)
    """
    callProcess :: FilePath -> [String] -> IO ()
    -- runs a command and waits for it; raises an IOError if it fails
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _call("callProcess", proc(executable, args)))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callProcess)  #378 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def callCommand(command: str) -> IO[Unit]:  #386 (line in Coconut source)
    """
    callCommand :: String -> IO ()
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _call("callCommand", shell(command)))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callCommand)  #386 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def system(command: str) -> IO[ExitCode]:  #393 (line in Coconut source)
    """
    system :: String -> IO ExitCode
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _exit_code(_popen(shell(command)).wait()))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(system)  #393 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def rawSystem(executable: str, args: _coconut.typing.Iterable[str]) -> IO[ExitCode]:  #400 (line in Coconut source)
    """
    rawSystem :: String -> [String] -> IO ExitCode
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _exit_code(_popen(proc(executable, args)).wait()))  #404 (line in Coconut source)


#: runCommand :: String -> IO ProcessHandle
if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawSystem)  #400 (line in Coconut source)


runCommand = spawnCommand  #408 (line in Coconut source)

#: type Pid = CPid
Pid = int  #411 (line in Coconut source)

cmdspec = ((lambda _coconut_obj: _coconut_obj.cmdspec) if TYPE_CHECKING else _coconut.operator.attrgetter("cmdspec"))  #413 (line in Coconut source)
cwd = ((lambda _coconut_obj: _coconut_obj.cwd) if TYPE_CHECKING else _coconut.operator.attrgetter("cwd"))  #414 (line in Coconut source)
env = ((lambda _coconut_obj: _coconut_obj.env) if TYPE_CHECKING else _coconut.operator.attrgetter("env"))  #415 (line in Coconut source)
std_in = ((lambda _coconut_obj: _coconut_obj.std_in) if TYPE_CHECKING else _coconut.operator.attrgetter("std_in"))  #416 (line in Coconut source)
std_out = ((lambda _coconut_obj: _coconut_obj.std_out) if TYPE_CHECKING else _coconut.operator.attrgetter("std_out"))  #417 (line in Coconut source)
std_err = ((lambda _coconut_obj: _coconut_obj.std_err) if TYPE_CHECKING else _coconut.operator.attrgetter("std_err"))  #418 (line in Coconut source)


__all__ = [  #421 (line in Coconut source)
    "CmdSpec",  #422 (line in Coconut source)
    "ShellCommand",  #423 (line in Coconut source)
    "RawCommand",  #424 (line in Coconut source)
    "StdStream",  #425 (line in Coconut source)
    "Inherit",  #426 (line in Coconut source)
    "UseHandle",  #427 (line in Coconut source)
    "CreatePipe",  #428 (line in Coconut source)
    "NoStream",  #429 (line in Coconut source)
    "CreateProcess",  #430 (line in Coconut source)
    "proc",  #431 (line in Coconut source)
    "shell",  #432 (line in Coconut source)
    "ProcessHandle",  #433 (line in Coconut source)
    "createProcess",  #434 (line in Coconut source)
    "cleanupProcess",  #435 (line in Coconut source)
    "withCreateProcess",  #436 (line in Coconut source)
    "spawnProcess",  #437 (line in Coconut source)
    "spawnCommand",  #438 (line in Coconut source)
    "waitForProcess",  #439 (line in Coconut source)
    "getProcessExitCode",  #440 (line in Coconut source)
    "terminateProcess",  #441 (line in Coconut source)
    "getPid",  #442 (line in Coconut source)
    "readCreateProcessWithExitCode",  #443 (line in Coconut source)
    "readProcessWithExitCode",  #444 (line in Coconut source)
    "readCreateProcess",  #445 (line in Coconut source)
    "readProcess",  #446 (line in Coconut source)
    "callProcess",  #447 (line in Coconut source)
    "callCommand",  #448 (line in Coconut source)
    "system",  #449 (line in Coconut source)
    "rawSystem",  #450 (line in Coconut source)
    "cmdspec",  #451 (line in Coconut source)
    "cwd",  #452 (line in Coconut source)
    "env",  #453 (line in Coconut source)
    "std_in",  #454 (line in Coconut source)
    "std_out",  #455 (line in Coconut source)
    "std_err",  #456 (line in Coconut source)
    "createProcess_",  #457 (line in Coconut source)
    "callCreateProcess",  #458 (line in Coconut source)
    "showCommandForUser",  #459 (line in Coconut source)
    "Pid",  #460 (line in Coconut source)
    "getCurrentPid",  #461 (line in Coconut source)
    "interruptProcessGroupOf",  #462 (line in Coconut source)
    "createPipe",  #463 (line in Coconut source)
    "createPipeFd",  #464 (line in Coconut source)
    "runProcess",  #465 (line in Coconut source)
    "runCommand",  #466 (line in Coconut source)
    "runInteractiveProcess",  #467 (line in Coconut source)
    "runInteractiveCommand"]  #468 (line in Coconut source)
