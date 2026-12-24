#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe5cbc007

# Compiled with Coconut version 3.4.0-post_dev38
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
import os as _os  #8 (line in Coconut source)
import select as _select  #9 (line in Coconut source)
import signal as _signal  #10 (line in Coconut source)
import subprocess as _subprocess  #11 (line in Coconut source)
import sys as _sys  #12 (line in Coconut source)

from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #16 (line in Coconut source)
from prelude.Control.Exception import bracket  #17 (line in Coconut source)
from prelude.System.Exit import ExitCode  #18 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #18 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #18 (line in Coconut source)


class _coconut_union_CmdSpec(_coconut.union_base):  #21 (line in Coconut source)
    """
    data CmdSpec = ShellCommand String | RawCommand FilePath [String]
    """  #24 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ShellCommand], _coconut.typing.Type[RawCommand]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CmdSpec]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('ShellCommand', 'RawCommand')  #21 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CmdSpec'))(_coconut_union_CmdSpec)  #21 (line in Coconut source)
class ShellCommand(_coconut_union_CmdSpec, _coconut.typing.NamedTuple("ShellCommand", [("command", 'str')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('command',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        command: str  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (command,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('command',))  #25 (line in Coconut source)
class RawCommand(_coconut_union_CmdSpec, _coconut.typing.NamedTuple("RawCommand", [("executable", 'str'), ("args", 'T.Tuple[str, ...]')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('executable', 'args')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        executable: str  #26 (line in Coconut source)
        args: T.Tuple[str, ...]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (executable, args,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('executable', 'args'))  #26 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    CmdSpec = ShellCommand | RawCommand  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_CmdSpec.__union_variants__ = (ShellCommand, RawCommand)  #21 (line in Coconut source)
    _coconut_union_CmdSpec.__union__ = _coconut_union_CmdSpec  #21 (line in Coconut source)
    CmdSpec = _coconut_union_CmdSpec  #21 (line in Coconut source)

class _coconut_union_StdStream(_coconut.union_base):  #29 (line in Coconut source)
    """
    data StdStream = Inherit | UseHandle Handle | CreatePipe | NoStream
    """  #32 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Inherit], _coconut.typing.Type[UseHandle], _coconut.typing.Type[CreatePipe], _coconut.typing.Type[NoStream]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StdStream]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('Inherit', 'UseHandle', 'CreatePipe', 'NoStream')  #29 (line in Coconut source)
_coconut.class_named(_coconut_py_str('StdStream'))(_coconut_union_StdStream)  #29 (line in Coconut source)
class Inherit(_coconut_union_StdStream, _coconut.collections.namedtuple("Inherit", ()), _coconut.union_variant):  #33 (line in Coconut source)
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

class UseHandle(_coconut_union_StdStream, _coconut.typing.NamedTuple("UseHandle", [("handle", 'T.Any')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('handle',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        handle: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handle,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handle',))  #34 (line in Coconut source)
class CreatePipe(_coconut_union_StdStream, _coconut.collections.namedtuple("CreatePipe", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

class NoStream(_coconut_union_StdStream, _coconut.collections.namedtuple("NoStream", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)



if TYPE_CHECKING:  #29 (line in Coconut source)
    StdStream = Inherit | UseHandle | CreatePipe | NoStream  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_StdStream.__union_variants__ = (Inherit, UseHandle, CreatePipe, NoStream)  #29 (line in Coconut source)
    _coconut_union_StdStream.__union__ = _coconut_union_StdStream  #29 (line in Coconut source)
    StdStream = _coconut_union_StdStream  #29 (line in Coconut source)

class CreateProcess(_coconut.typing.NamedTuple("CreateProcess", [("cmdspec", 'CmdSpec'), ("cwd", 'Maybe[str]'), ("env", 'Maybe[T.Any]'), ("std_in", 'StdStream'), ("std_out", 'StdStream'), ("std_err", 'StdStream'), ("close_fds", 'bool'), ("create_group", 'bool'), ("new_session", 'bool'), ("child_group", 'Maybe[int]'), ("child_user", 'Maybe[int]')])):  #39 (line in Coconut source)
    """
    data CreateProcess = CreateProcess {cmdspec, cwd, env, std_in, std_out, std_err, close_fds, create_group, new_session, child_group, child_user}
    -- (Python opens files so that other processes don't get them, whether or
    --  not close_fds is set)
    -- build one with proc or shell, then change fields with _replace, as
    --  in proc("ls", []) ._replace(cwd=Just("/tmp"))
    """  #58 (line in Coconut source)


    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('cmdspec', 'cwd', 'env', 'std_in', 'std_out', 'std_err', 'close_fds', 'create_group', 'new_session', 'child_group', 'child_user')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        cmdspec: CmdSpec  #39 (line in Coconut source)
        cwd: Maybe[str]  #39 (line in Coconut source)
        env: Maybe[T.Any]  #39 (line in Coconut source)
        std_in: StdStream  #39 (line in Coconut source)
        std_out: StdStream  #39 (line in Coconut source)
        std_err: StdStream  #39 (line in Coconut source)
        close_fds: bool  #39 (line in Coconut source)
        create_group: bool  #39 (line in Coconut source)
        new_session: bool  #39 (line in Coconut source)
        child_group: Maybe[int]  #39 (line in Coconut source)
        child_user: Maybe[int]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cmdspec, cwd, env, std_in, std_out, std_err, close_fds, create_group, new_session, child_group, child_user,) = _coconut.data_field_getters(11)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    def __new__(cls,  #39 (line in Coconut source)
        cmdspec: CmdSpec,  #40 (line in Coconut source)
        cwd: Maybe[str]=nothing,  #41 (line in Coconut source)
        env: Maybe[T.Any]=nothing,  #42 (line in Coconut source)
        std_in: StdStream=Inherit(),  #43 (line in Coconut source)
        std_out: StdStream=Inherit(),  #44 (line in Coconut source)
        std_err: StdStream=Inherit(),  #45 (line in Coconut source)
        close_fds: bool=True,  #46 (line in Coconut source)
        create_group: bool=False,  #47 (line in Coconut source)
        new_session: bool=False,  #48 (line in Coconut source)
        child_group: Maybe[int]=nothing,  #49 (line in Coconut source)
        child_user: Maybe[int]=nothing):  #50 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cmdspec, cwd, env, std_in, std_out, std_err, close_fds, create_group, new_session, child_group, child_user))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7], 9: __new__.__defaults__[8], 10: __new__.__defaults__[9]}  #39 (line in Coconut source)
        _field_defaults = {"cwd": __new__.__defaults__[0], "env": __new__.__defaults__[1], "std_in": __new__.__defaults__[2], "std_out": __new__.__defaults__[3], "std_err": __new__.__defaults__[4], "close_fds": __new__.__defaults__[5], "create_group": __new__.__defaults__[6], "new_session": __new__.__defaults__[7], "child_group": __new__.__defaults__[8], "child_user": __new__.__defaults__[9]}  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cmdspec', 'cwd', 'env', 'std_in', 'std_out', 'std_err', 'close_fds', 'create_group', 'new_session', 'child_group', 'child_user'))  #39 (line in Coconut source)

def proc(executable: str, args: _coconut.typing.Iterable[str]) -> CreateProcess:  #61 (line in Coconut source)
    """
    proc :: FilePath -> [String] -> CreateProcess
    """  #64 (line in Coconut source)
    return CreateProcess(RawCommand(executable, tuple(args)))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proc)  #61 (line in Coconut source)


def shell(command: str) -> CreateProcess:  #68 (line in Coconut source)
    """
    shell :: String -> CreateProcess
    -- runs command with the system shell
    """  #72 (line in Coconut source)
    return CreateProcess(ShellCommand(command))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shell)  #68 (line in Coconut source)


class ProcessHandle(_coconut.typing.NamedTuple("ProcessHandle", [("popen", '_subprocess.Popen')])):  #76 (line in Coconut source)
    """
    data ProcessHandle
    -- a running (or finished) process
    """  #80 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('popen',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        popen: _subprocess.Popen  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (popen,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

    def __repr__(self) -> str:  #81 (line in Coconut source)
        return "<ProcessHandle " + str(self.popen.pid) + ">"  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('popen',))  #81 (line in Coconut source)

def _from_maybe(m: Maybe) -> T.Any:  #84 (line in Coconut source)
    return m.x if (isinstance)(m, Just) else None  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_maybe)  #84 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    def _stream(s: StdStream) -> T.Any:  #88 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #88 (line in Coconut source)
            if _coconut.isinstance(s, UseHandle) or _coconut.isinstance(s, CreatePipe) or _coconut.isinstance(s, NoStream) or _coconut.isinstance(s, Inherit):  #88 (line in Coconut source)
                pass  #88 (line in Coconut source)
            else:  #88 (line in Coconut source)
                _coconut.match_must_be_total(s)  #88 (line in Coconut source)
        if _coconut.isinstance(s, UseHandle):  #90 (line in Coconut source)
            handle = s.handle  #90 (line in Coconut source)
            return handle  #90 (line in Coconut source)
        if _coconut.isinstance(s, CreatePipe):  #91 (line in Coconut source)
            return _subprocess.PIPE  #91 (line in Coconut source)
        if _coconut.isinstance(s, NoStream):  #92 (line in Coconut source)
            return _subprocess.DEVNULL  #92 (line in Coconut source)
        if _coconut.isinstance(s, Inherit):  #93 (line in Coconut source)
            return None  #93 (line in Coconut source)


        raise _coconut.NotImplementedError  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    @_coconut_match_params('1 s', {"s": 'StdStream', "return": 'T.Any'})  #88 (line in Coconut source)
    def _stream(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, UseHandle):  #90 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is UseHandle and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, UseHandle, 'UseHandle', 1)  #90 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_handle = _coconut_match_temp_1[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #90 (line in Coconut source)

                return handle  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, CreatePipe):  #91 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is CreatePipe and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, CreatePipe, 'CreatePipe', 0)  #91 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)

                return _subprocess.PIPE  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NoStream):  #92 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is NoStream and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, NoStream, 'NoStream', 0)  #92 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)

                return _subprocess.DEVNULL  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Inherit):  #93 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Inherit and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Inherit, 'Inherit', 0)  #93 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)

                return None  #93 (line in Coconut source)



        if _coconut_match_check_0 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stream:', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




if TYPE_CHECKING:  #96 (line in Coconut source)
    def _command(spec: CmdSpec) -> _coconut.typing.Union[str, T.List[str]]:  #96 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #96 (line in Coconut source)
            if _coconut.isinstance(spec, ShellCommand) or _coconut.isinstance(spec, RawCommand):  #96 (line in Coconut source)
                pass  #96 (line in Coconut source)
            else:  #96 (line in Coconut source)
                _coconut.match_must_be_total(spec)  #96 (line in Coconut source)
        if _coconut.isinstance(spec, ShellCommand):  #98 (line in Coconut source)
            command = spec.command  #98 (line in Coconut source)
            return command  #98 (line in Coconut source)
        if _coconut.isinstance(spec, RawCommand):  #99 (line in Coconut source)
            executable = spec.executable  #99 (line in Coconut source)
            args = spec.args  #99 (line in Coconut source)
            return [executable, *args]  #99 (line in Coconut source)


        raise _coconut.NotImplementedError  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    @_coconut_match_params('1 spec', {"spec": 'CmdSpec', "return": '_coconut.typing.Union[str, T.List[str]]'})  #96 (line in Coconut source)
    def _command(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        if not _coconut_match_check_1:  #98 (line in Coconut source)
            if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ShellCommand):  #98 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ShellCommand and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, ShellCommand, 'ShellCommand', 1)  #98 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_command = _coconut_match_temp_9[0]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)
                command = _coconut_match_set_name_command  #98 (line in Coconut source)

                return command  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, RawCommand):  #99 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is RawCommand and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, RawCommand, 'RawCommand', 2)  #99 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_executable = _coconut_match_temp_11[0]  #99 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_11[1]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                executable = _coconut_match_set_name_executable  #99 (line in Coconut source)
                args = _coconut_match_set_name_args  #99 (line in Coconut source)

                return [executable, *args]  #99 (line in Coconut source)



        if _coconut_match_check_1 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _command:', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




def _new_group() -> T.Dict[str, T.Any]:  #102 (line in Coconut source)
    return ({"creationflags": getattr(_subprocess, "CREATE_NEW_PROCESS_GROUP")}  #103 (line in Coconut source)
        if _os.name == "nt"  #104 (line in Coconut source)
        else {"process_group": 0} if _sys.version_info >= (3, 11)  #105 (line in Coconut source)
        else {"preexec_fn": _os.setpgrp})  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_group)  #102 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def _popen(cp: CreateProcess, **kwargs: T.Any) -> _subprocess.Popen:  #110 (line in Coconut source)
    return _coconut_tail_call_of(_subprocess.Popen)(  #111 (line in Coconut source)
        _command(cp.cmdspec),  #112 (line in Coconut source)
        shell=(isinstance)(cp.cmdspec, ShellCommand),  #113 (line in Coconut source)
        cwd=_from_maybe(cp.cwd),  #114 (line in Coconut source)
        env=((lambda e: None if e is None else dict(e)))(_from_maybe(cp.env)),  #115 (line in Coconut source)
        text=True,  #116 (line in Coconut source)
        close_fds=cp.close_fds,  #117 (line in Coconut source)
        start_new_session=cp.new_session,  #118 (line in Coconut source)
        **(_new_group() if cp.create_group else {}),  #119 (line in Coconut source)
        **({"group": cp.child_group.x} if (isinstance)(cp.child_group, Just) else {}),  #120 (line in Coconut source)
        **({"user": cp.child_user.x} if (isinstance)(cp.child_user, Just) else {}), **({  #121 (line in Coconut source)
                "stdin": _stream(cp.std_in),  #124 (line in Coconut source)
                "stdout": _stream(cp.std_out),  #125 (line in Coconut source)
                "stderr": _stream(cp.std_err)}  #126 (line in Coconut source)
            | kwargs))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_popen)  #110 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _maybe_pipe(pipe: T.Any) -> Maybe:  #133 (line in Coconut source)
    if pipe is None:  #134 (line in Coconut source)
        return nothing  #134 (line in Coconut source)
    return _coconut_tail_call_of(Just)(pipe)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_pipe)  #133 (line in Coconut source)


def _create_process(cp: CreateProcess) -> (_coconut.typing.Tuple[Maybe, Maybe, Maybe, ProcessHandle]):  #137 (line in Coconut source)
    _coconut_where_p_0 = _popen(cp)  #139 (line in Coconut source)


    return (_maybe_pipe(_coconut_where_p_0.stdin), _maybe_pipe(_coconut_where_p_0.stdout), _maybe_pipe(_coconut_where_p_0.stderr), ProcessHandle(_coconut_where_p_0))  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_create_process)  #137 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def createProcess(cp: CreateProcess) -> IO[(_coconut.typing.Tuple[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle])]:  #142 (line in Coconut source)
    """
    createProcess :: CreateProcess -> IO (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle)
    -- starts the process; each Handle is Just for a stream that's a CreatePipe
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _create_process(cp))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createProcess)  #142 (line in Coconut source)


def _cleanup(handles: (_coconut.typing.Tuple[Maybe, Maybe, Maybe, ProcessHandle])) -> (_coconut.typing.Tuple[()]):  #150 (line in Coconut source)
    consume((h.x.close() for h in handles[:3] if (isinstance)(h, Just)))  #151 (line in Coconut source)
    popen = handles[3].popen  #152 (line in Coconut source)
    if popen.poll() is None:  #153 (line in Coconut source)
        popen.terminate()  #154 (line in Coconut source)
        popen.wait()  #155 (line in Coconut source)
    return ()  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cleanup)  #150 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def cleanupProcess(handles: (_coconut.typing.Tuple[Maybe, Maybe, Maybe, ProcessHandle])) -> IO[Unit]:  #159 (line in Coconut source)
    """
    cleanupProcess :: (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle) -> IO ()
    -- closes the pipes and terminates the process if it's still running
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _cleanup(handles))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cleanupProcess)  #159 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def withCreateProcess(  #167 (line in Coconut source)
    cp: CreateProcess,  #168 (line in Coconut source)
    action: _coconut.typing.Callable[[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle], IO[_coconut_typevar_R_0]]  #169 (line in Coconut source)
    ) -> IO[_coconut_typevar_R_0]:  #170 (line in Coconut source)
    """
    withCreateProcess :: CreateProcess -> (Maybe Handle -> Maybe Handle -> Maybe Handle -> ProcessHandle -> IO a) -> IO a
    -- runs action on a new process, cleaning it up afterwards (even if
    --  action raises)
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(createProcess(cp), cleanupProcess, lambda handles: action(*handles))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCreateProcess)  #167 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def createProcess_(  #179 (line in Coconut source)
    name: str, cp: CreateProcess  #180 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle])]:  #181 (line in Coconut source)
    """
    createProcess_ :: String -> CreateProcess -> IO (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle)
    -- createProcess, with the name of the function that's calling it
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(createProcess)(cp)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createProcess_)  #179 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def runProcess(  #189 (line in Coconut source)
    executable: str,  #190 (line in Coconut source)
    args: _coconut.typing.Iterable[str],  #191 (line in Coconut source)
    cwd: Maybe[str],  #192 (line in Coconut source)
    env: Maybe[T.Any],  #193 (line in Coconut source)
    std_in: Maybe[T.Any],  #194 (line in Coconut source)
    std_out: Maybe[T.Any],  #195 (line in Coconut source)
    std_err: Maybe[T.Any]  #196 (line in Coconut source)
    ) -> IO[ProcessHandle]:  #197 (line in Coconut source)
    """
    runProcess :: FilePath -> [String] -> Maybe FilePath -> Maybe [(String, String)] -> Maybe Handle -> Maybe Handle -> Maybe Handle -> IO ProcessHandle
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ProcessHandle(_popen(  #201 (line in Coconut source)
        proc(executable, args)._replace(  #202 (line in Coconut source)
            cwd=cwd,  #203 (line in Coconut source)
            env=env,  #204 (line in Coconut source)
            std_in=_given(std_in),  #205 (line in Coconut source)
            std_out=_given(std_out),  #206 (line in Coconut source)
            std_err=_given(std_err)))))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProcess)  #189 (line in Coconut source)


def _given(handle: Maybe[T.Any]) -> StdStream:  #212 (line in Coconut source)
    return UseHandle(handle.x) if (isinstance)(handle, Just) else Inherit()  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_given)  #212 (line in Coconut source)


def _interactive(cp: CreateProcess) -> (_coconut.typing.Tuple[T.Any, T.Any, T.Any, ProcessHandle]):  #216 (line in Coconut source)
    _coconut_where_p_1 = _popen(  #218 (line in Coconut source)
        cp._replace(std_in=CreatePipe(), std_out=CreatePipe(), std_err=CreatePipe()))  #219 (line in Coconut source)


    return (_coconut_where_p_1.stdin, _coconut_where_p_1.stdout, _coconut_where_p_1.stderr, ProcessHandle(_coconut_where_p_1))  #217 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interactive)  #216 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def runInteractiveProcess(  #223 (line in Coconut source)
    executable: str, args: _coconut.typing.Iterable[str], cwd: Maybe[str], env: Maybe[T.Any]  #224 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[T.Any, T.Any, T.Any, ProcessHandle])]:  #225 (line in Coconut source)
    """
    runInteractiveProcess :: FilePath -> [String] -> Maybe FilePath -> Maybe [(String, String)] -> IO (Handle, Handle, Handle, ProcessHandle)
    -- starts a process with pipes to its input, output, and error output
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _interactive(proc(executable, args)._replace(cwd=cwd, env=env)))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInteractiveProcess)  #223 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def runInteractiveCommand(command: str) -> IO[(_coconut.typing.Tuple[T.Any, T.Any, T.Any, ProcessHandle])]:  #233 (line in Coconut source)
    """
    runInteractiveCommand :: String -> IO (Handle, Handle, Handle, ProcessHandle)
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _interactive(shell(command)))  #237 (line in Coconut source)


#: createPipeFd :: IO (FD, FD)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInteractiveCommand)  #233 (line in Coconut source)


createPipeFd: IO[(_coconut.typing.Tuple[int, int])] = IO(_os.pipe)  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)

#: createPipe :: IO (Handle, Handle)
#: -- a new pipe's (read end, write end)
if TYPE_CHECKING:  #245 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((open(r), open(w, "w"))) for [r, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #245 (line in Coconut source)
else:  #245 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #245 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)
        _coconut_match_check_2 = False  #245 (line in Coconut source)
        if TYPE_CHECKING:  #245 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #245 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #245 (line in Coconut source)
            r = _coconut_sentinel  #245 (line in Coconut source)
            w = _coconut_sentinel  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        if _coconut_match_args_len == 1:  #245 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[0]  #245 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #245 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_12[0]  #245 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_12[1]  #245 (line in Coconut source)
                if not _coconut_match_kwargs:  #245 (line in Coconut source)
                    _coconut_match_check_2 = True  #245 (line in Coconut source)
        if _coconut_match_check_2:  #245 (line in Coconut source)
            r = _coconut_match_set_name_r  #245 (line in Coconut source)
            w = _coconut_match_set_name_w  #245 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #245 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'createPipe: IO[(T.Any; T.Any)] = createPipeFd.__fmap__(def ((r, w)) => (open(r), open(w, "w")))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #245 (line in Coconut source)
        if _coconut_match_check_2 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('createPipe: IO[(T.Any; T.Any)] = createPipeFd.__fmap__(def ((r, w)) => (open(r), open(w, "w")))', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)
        return (open(r), open(w, "w"))  #245 (line in Coconut source)

createPipe: IO[(_coconut.typing.Tuple[T.Any, T.Any])] = createPipeFd.__fmap__(((lambda _coconut_lambda_arg_0: ([((open(r), open(w, "w"))) for [r, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #245 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def spawnProcess(executable: str, args: _coconut.typing.Iterable[str]) -> IO[ProcessHandle]:  #248 (line in Coconut source)
    """
    spawnProcess :: FilePath -> [String] -> IO ProcessHandle
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ProcessHandle(_popen(proc(executable, args))))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnProcess)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def spawnCommand(command: str) -> IO[ProcessHandle]:  #255 (line in Coconut source)
    """
    spawnCommand :: String -> IO ProcessHandle
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ProcessHandle(_popen(shell(command))))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnCommand)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def _exit_code(code: int) -> ExitCode:  #262 (line in Coconut source)
    if code == 0:  #263 (line in Coconut source)
        return _coconut_tail_call_of(ExitSuccess)()  #263 (line in Coconut source)
    return _coconut_tail_call_of(ExitFailure)(code)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exit_code)  #262 (line in Coconut source)


def _exit_signal(popen: _subprocess.Popen) -> _coconut.typing.Optional[int]:  #266 (line in Coconut source)
    """A file descriptor that's readable once the process has exited, where there's such a thing."""  #267 (line in Coconut source)
# (Python only has it if the system that it was built on did)
    try:  #269 (line in Coconut source)
        return getattr(_os, "pidfd_open", const(None))(popen.pid)  #270 (line in Coconut source)
    except OSError:  #271 (line in Coconut source)
        return None  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exit_signal)  #266 (line in Coconut source)


def _pause(popen: _subprocess.Popen, fd: _coconut.typing.Optional[int]) -> None:  #275 (line in Coconut source)
    """Waits for the process, for a little while."""  #276 (line in Coconut source)
    if fd is None:  #277 (line in Coconut source)
        try:  #278 (line in Coconut source)
            popen.wait(0.05)  #279 (line in Coconut source)
        except _subprocess.TimeoutExpired:  #280 (line in Coconut source)
            pass  #281 (line in Coconut source)
    else:  #282 (line in Coconut source)
        poller = _select.poll()  #283 (line in Coconut source)
        poller.register(fd, _select.POLLIN)  #284 (line in Coconut source)
        poller.poll(50)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pause)  #275 (line in Coconut source)


def _wait(popen: _subprocess.Popen) -> int:  #288 (line in Coconut source)
    """
    Waits for a process, as popen.wait does, except that an asynchronous
    exception (like cancel's, or timeout's) can interrupt it, as in Haskell;
    it couldn't arrive during one long call.
    """  #293 (line in Coconut source)
    fd = _exit_signal(popen)  #294 (line in Coconut source)
    try:  #295 (line in Coconut source)
        while popen.poll() is None:  #296 (line in Coconut source)
            _interruptible_point()  #297 (line in Coconut source)
            _pause(popen, fd)  #298 (line in Coconut source)
    finally:  #299 (line in Coconut source)
        if fd is not None:  #300 (line in Coconut source)
            _os.close(fd)  #301 (line in Coconut source)
    return popen.returncode  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #288 (line in Coconut source)


def _run_to_end(cp: CreateProcess) -> ExitCode:  #305 (line in Coconut source)
    """Runs a command, which doesn't go on if waiting for it is interrupted."""  #306 (line in Coconut source)
    popen = _popen(cp)  #307 (line in Coconut source)
    try:  #308 (line in Coconut source)
        return _exit_code(_wait(popen))  #309 (line in Coconut source)
    except BaseException:  #310 (line in Coconut source)
        popen.terminate()  #311 (line in Coconut source)
        popen.wait()  #312 (line in Coconut source)
        raise  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_to_end)  #305 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def waitForProcess(ph: ProcessHandle) -> IO[ExitCode]:  #316 (line in Coconut source)
    """
    waitForProcess :: ProcessHandle -> IO ExitCode
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _exit_code(_wait(ph.popen)))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitForProcess)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def getProcessExitCode(ph: ProcessHandle) -> IO[Maybe[ExitCode]]:  #323 (line in Coconut source)
    """
    getProcessExitCode :: ProcessHandle -> IO (Maybe ExitCode)
    -- Nothing while the process is still running
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #328 (line in Coconut source)
            lambda: ((lambda code: nothing if code is None else Just(_exit_code(code))))(  #330 (line in Coconut source)
        ph.popen.poll()))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getProcessExitCode)  #323 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def terminateProcess(ph: ProcessHandle) -> IO[Unit]:  #335 (line in Coconut source)
    """
    terminateProcess :: ProcessHandle -> IO ()
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: ph.popen.terminate()))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(terminateProcess)  #335 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def getPid(ph: ProcessHandle) -> IO[Maybe[int]]:  #342 (line in Coconut source)
    """
    getPid :: ProcessHandle -> IO (Maybe Pid)
    -- Nothing once the process has finished
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: nothing if ph.popen.poll() is not None else Just(ph.popen.pid))  #347 (line in Coconut source)


#: getCurrentPid :: IO Pid
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPid)  #342 (line in Coconut source)


getCurrentPid: IO[int] = IO(_os.getpid)  #351 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #351 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def _interrupt_group(popen: _subprocess.Popen) -> None:  #354 (line in Coconut source)
    if _os.name == "nt":  #355 (line in Coconut source)
        return _coconut_tail_call_of(popen.send_signal)(getattr(_signal, "CTRL_BREAK_EVENT"))  #355 (line in Coconut source)
    return _coconut_tail_call_of(_os.killpg)(  #355 (line in Coconut source)
        _os.getpgid(popen.pid), _signal.SIGINT)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interrupt_group)  #354 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def interruptProcessGroupOf(ph: ProcessHandle) -> IO[Unit]:  #360 (line in Coconut source)
    """
    interruptProcessGroupOf :: ProcessHandle -> IO ()
    -- interrupts (with SIGINT) every process in the process's group, which is
    --  this process's group too unless it was started with create_group
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := _interrupt_group(ph.popen)) is None else __coconut_none_coalesce_0__))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interruptProcessGroupOf)  #360 (line in Coconut source)


def _quote(arg: str) -> str:  #369 (line in Coconut source)
    return (  #370 (line in Coconut source)
        arg  #371 (line in Coconut source)
        if arg and all((c.isalnum() or c in "-_.,/" for c in arg))  #372 (line in Coconut source)
        else "'" + arg.replace("'", "'\\''") + "'")  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quote)  #369 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def showCommandForUser(executable: str, args: _coconut.typing.Iterable[str]) -> str:  #377 (line in Coconut source)
    """
    showCommandForUser :: FilePath -> [String] -> String
    -- the command as it could be typed into a shell
    """  #381 (line in Coconut source)
    if _os.name == "nt":  #384 (line in Coconut source)
        return _coconut_tail_call_of(_subprocess.list2cmdline)([executable, *args])  #383 (line in Coconut source)
    return " ".join(map(_quote, [executable, *args]))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCommandForUser)  #377 (line in Coconut source)


def _describe(cp: CreateProcess) -> str:  #389 (line in Coconut source)
    _coconut_case_match_to_0 = cp.cmdspec  #389 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #390 (line in Coconut source)
    if TYPE_CHECKING:  #390 (line in Coconut source)
        _coconut_match_set_name_command = _coconut_sentinel  #390 (line in Coconut source)
        command = _coconut_sentinel  #390 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, ShellCommand):  #390 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ShellCommand and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ShellCommand, 'ShellCommand', 1)  #390 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #390 (line in Coconut source)
            _coconut_match_set_name_command = _coconut_match_temp_13[0]  #390 (line in Coconut source)
            _coconut_case_match_check_0 = True  #390 (line in Coconut source)
    if _coconut_case_match_check_0:  #390 (line in Coconut source)
        command = _coconut_match_set_name_command  #390 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #390 (line in Coconut source)
        return command  #390 (line in Coconut source)
    if TYPE_CHECKING:  # type: ignore  #391 (line in Coconut source)
        try: assert not _coconut.isinstance(cp.cmdspec, ShellCommand)  # type: ignore  #391 (line in Coconut source)
        finally: pass  # type: ignore  #391 (line in Coconut source)
    return " ".join((cp.cmdspec.executable,) + cp.cmdspec.args)  # type: ignore  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_describe)  #389 (line in Coconut source)


def _run(cp: CreateProcess, stdin: str) -> (_coconut.typing.Tuple[ExitCode, str, str]):  #394 (line in Coconut source)
    _coconut_where_p_2 = _popen(  #396 (line in Coconut source)
        cp, stdin=_subprocess.PIPE, stdout=_subprocess.PIPE, stderr=_subprocess.PIPE)  #397 (line in Coconut source)
    _coconut_where_out_0, _coconut_where_err_0 = _coconut_where_p_2.communicate(stdin)  #399 (line in Coconut source)


    return (_exit_code(_coconut_where_p_2.returncode), _coconut_where_out_0 or "", _coconut_where_err_0 or "")  #395 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #394 (line in Coconut source)


def _check(name: str, cp: CreateProcess, code: ExitCode) -> (_coconut.typing.Tuple[()]):  #402 (line in Coconut source)
    _coconut_match_to_0 = code  #403 (line in Coconut source)
    _coconut_match_check_3 = False  #403 (line in Coconut source)
    if TYPE_CHECKING:  #403 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #403 (line in Coconut source)
        n = _coconut_sentinel  #403 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, ExitFailure):  #403 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_to_0, ExitFailure, 'ExitFailure', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #403 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_14[0]  #403 (line in Coconut source)
            _coconut_match_check_3 = True  #403 (line in Coconut source)
    if _coconut_match_check_3:  #403 (line in Coconut source)
        n = _coconut_match_set_name_n  #403 (line in Coconut source)
    if _coconut_match_check_3:  #403 (line in Coconut source)
        raise OSError(f"{name}: {_describe(cp)} (exit {n}): failed")  #404 (line in Coconut source)
    elif TYPE_CHECKING:  #404 (line in Coconut source)
        try: assert not _coconut.isinstance(code, _coconut.unhandled_data_type(ExitFailure, 1)[0] or ExitFailure)  #404 (line in Coconut source)
        finally: pass  #404 (line in Coconut source)
    return ()  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #402 (line in Coconut source)


def _read(cp: CreateProcess, stdin: str) -> str:  #408 (line in Coconut source)
    _coconut_where_p_3 = _popen(cp, stdin=_subprocess.PIPE, stdout=_subprocess.PIPE)  #410 (line in Coconut source)
    _coconut_where_out_1 = _coconut_where_p_3.communicate(stdin)[0]  #411 (line in Coconut source)


    return ident(_coconut_where_out_1 or "", side_effect=lambda _: _check("readCreateProcess", cp, _exit_code(_coconut_where_p_3.returncode)))  #409 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #408 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def readCreateProcessWithExitCode(cp: CreateProcess, stdin: str) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #414 (line in Coconut source)
    """
    readCreateProcessWithExitCode :: CreateProcess -> String -> IO (ExitCode, String, String)
    -- runs the process with stdin as its input, returning its exit code,
    --  output, and error output
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run(cp, stdin))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readCreateProcessWithExitCode)  #414 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def readProcessWithExitCode(executable: str, args: _coconut.typing.Iterable[str], stdin: str) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #423 (line in Coconut source)
    """
    readProcessWithExitCode :: FilePath -> [String] -> String -> IO (ExitCode, String, String)
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of(readCreateProcessWithExitCode)(proc(executable, args), stdin)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessWithExitCode)  #423 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def readCreateProcess(cp: CreateProcess, stdin: str) -> IO[str]:  #430 (line in Coconut source)
    """
    readCreateProcess :: CreateProcess -> String -> IO String
    -- runs the process with stdin as its input, returning its output (its
    --  error output goes wherever std_err says); raises an IOError if it
    --  exits with a failure code
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read(cp, stdin))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readCreateProcess)  #430 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def readProcess(executable: str, args: _coconut.typing.Iterable[str], stdin: str) -> IO[str]:  #440 (line in Coconut source)
    """
    readProcess :: FilePath -> [String] -> String -> IO String
    -- e.g. unIO(readProcess("tr", ["a-z", "A-Z"], "hi")) == "HI"
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(readCreateProcess)(proc(executable, args), stdin)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcess)  #440 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def _call(name: str, cp: CreateProcess) -> (_coconut.typing.Tuple[()]):  #448 (line in Coconut source)
    return _coconut_tail_call_of(_check)(name, cp, _run_to_end(cp))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #448 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def callCreateProcess(cp: CreateProcess) -> IO[Unit]:  #452 (line in Coconut source)
    """
    callCreateProcess :: CreateProcess -> IO ()
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _call("callCreateProcess", cp))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callCreateProcess)  #452 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def callProcess(executable: str, args: _coconut.typing.Iterable[str]) -> IO[Unit]:  #459 (line in Coconut source)
    """
    callProcess :: FilePath -> [String] -> IO ()
    -- runs a command and waits for it; raises an IOError if it fails
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _call("callProcess", proc(executable, args)))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callProcess)  #459 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def callCommand(command: str) -> IO[Unit]:  #467 (line in Coconut source)
    """
    callCommand :: String -> IO ()
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _call("callCommand", shell(command)))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callCommand)  #467 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def system(command: str) -> IO[ExitCode]:  #474 (line in Coconut source)
    """
    system :: String -> IO ExitCode
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_to_end(shell(command)))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(system)  #474 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def rawSystem(executable: str, args: _coconut.typing.Iterable[str]) -> IO[ExitCode]:  #481 (line in Coconut source)
    """
    rawSystem :: String -> [String] -> IO ExitCode
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_to_end(proc(executable, args)))  #485 (line in Coconut source)


#: runCommand :: String -> IO ProcessHandle
if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawSystem)  #481 (line in Coconut source)


runCommand = spawnCommand  #489 (line in Coconut source)

#: type Pid = CPid
Pid = int  #492 (line in Coconut source)

cmdspec = ((lambda _coconut_obj: _coconut_obj.cmdspec) if TYPE_CHECKING else _coconut.operator.attrgetter("cmdspec"))  #494 (line in Coconut source)
cwd = ((lambda _coconut_obj: _coconut_obj.cwd) if TYPE_CHECKING else _coconut.operator.attrgetter("cwd"))  #495 (line in Coconut source)
env = ((lambda _coconut_obj: _coconut_obj.env) if TYPE_CHECKING else _coconut.operator.attrgetter("env"))  #496 (line in Coconut source)
std_in = ((lambda _coconut_obj: _coconut_obj.std_in) if TYPE_CHECKING else _coconut.operator.attrgetter("std_in"))  #497 (line in Coconut source)
std_out = ((lambda _coconut_obj: _coconut_obj.std_out) if TYPE_CHECKING else _coconut.operator.attrgetter("std_out"))  #498 (line in Coconut source)
std_err = ((lambda _coconut_obj: _coconut_obj.std_err) if TYPE_CHECKING else _coconut.operator.attrgetter("std_err"))  #499 (line in Coconut source)


__all__ = [  #502 (line in Coconut source)
    "CmdSpec",  #503 (line in Coconut source)
    "ShellCommand",  #504 (line in Coconut source)
    "RawCommand",  #505 (line in Coconut source)
    "StdStream",  #506 (line in Coconut source)
    "Inherit",  #507 (line in Coconut source)
    "UseHandle",  #508 (line in Coconut source)
    "CreatePipe",  #509 (line in Coconut source)
    "NoStream",  #510 (line in Coconut source)
    "CreateProcess",  #511 (line in Coconut source)
    "proc",  #512 (line in Coconut source)
    "shell",  #513 (line in Coconut source)
    "ProcessHandle",  #514 (line in Coconut source)
    "createProcess",  #515 (line in Coconut source)
    "cleanupProcess",  #516 (line in Coconut source)
    "withCreateProcess",  #517 (line in Coconut source)
    "spawnProcess",  #518 (line in Coconut source)
    "spawnCommand",  #519 (line in Coconut source)
    "waitForProcess",  #520 (line in Coconut source)
    "getProcessExitCode",  #521 (line in Coconut source)
    "terminateProcess",  #522 (line in Coconut source)
    "getPid",  #523 (line in Coconut source)
    "readCreateProcessWithExitCode",  #524 (line in Coconut source)
    "readProcessWithExitCode",  #525 (line in Coconut source)
    "readCreateProcess",  #526 (line in Coconut source)
    "readProcess",  #527 (line in Coconut source)
    "callProcess",  #528 (line in Coconut source)
    "callCommand",  #529 (line in Coconut source)
    "system",  #530 (line in Coconut source)
    "rawSystem",  #531 (line in Coconut source)
    "cmdspec",  #532 (line in Coconut source)
    "cwd",  #533 (line in Coconut source)
    "env",  #534 (line in Coconut source)
    "std_in",  #535 (line in Coconut source)
    "std_out",  #536 (line in Coconut source)
    "std_err",  #537 (line in Coconut source)
    "createProcess_",  #538 (line in Coconut source)
    "callCreateProcess",  #539 (line in Coconut source)
    "showCommandForUser",  #540 (line in Coconut source)
    "Pid",  #541 (line in Coconut source)
    "getCurrentPid",  #542 (line in Coconut source)
    "interruptProcessGroupOf",  #543 (line in Coconut source)
    "createPipe",  #544 (line in Coconut source)
    "createPipeFd",  #545 (line in Coconut source)
    "runProcess",  #546 (line in Coconut source)
    "runCommand",  #547 (line in Coconut source)
    "runInteractiveProcess",  #548 (line in Coconut source)
    "runInteractiveCommand"]  #549 (line in Coconut source)
