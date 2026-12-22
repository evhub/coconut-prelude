#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc4b7c37

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/System/Process.coco by the Coconut compiler; edit that file rather than this one.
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
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
import subprocess as _subprocess  #8 (line in Coconut source)

from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.Control.Exception import bracket  #12 (line in Coconut source)
from prelude.System.Exit import ExitCode  #13 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #13 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #13 (line in Coconut source)


class _coconut_union_CmdSpec(_coconut.union_base):  #16 (line in Coconut source)
    """
    data CmdSpec = ShellCommand String | RawCommand FilePath [String]
    """  #19 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ShellCommand], _coconut.typing.Type[RawCommand]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CmdSpec]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('ShellCommand', 'RawCommand')  #16 (line in Coconut source)
_coconut_union_CmdSpec.__name__ = _coconut_union_CmdSpec.__qualname__ = _coconut_py_str('CmdSpec')  #16 (line in Coconut source)
class ShellCommand(_coconut_union_CmdSpec, _coconut.typing.NamedTuple("ShellCommand", [("command", 'str')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('command',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (command,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

class RawCommand(_coconut_union_CmdSpec, _coconut.typing.NamedTuple("RawCommand", [("executable", 'str'), ("args", 'T.Tuple[str, ...]')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('executable', 'args')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (executable, args,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)



if TYPE_CHECKING:  #16 (line in Coconut source)
    CmdSpec = ShellCommand | RawCommand  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_CmdSpec.__union_variants__ = (ShellCommand, RawCommand)  #16 (line in Coconut source)
    _coconut_union_CmdSpec.__union__ = _coconut_union_CmdSpec  #16 (line in Coconut source)
    CmdSpec = _coconut_union_CmdSpec  #16 (line in Coconut source)

class _coconut_union_StdStream(_coconut.union_base):  #24 (line in Coconut source)
    """
    data StdStream = Inherit | UseHandle Handle | CreatePipe | NoStream
    """  #27 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Inherit], _coconut.typing.Type[UseHandle], _coconut.typing.Type[CreatePipe], _coconut.typing.Type[NoStream]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StdStream]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('Inherit', 'UseHandle', 'CreatePipe', 'NoStream')  #24 (line in Coconut source)
_coconut_union_StdStream.__name__ = _coconut_union_StdStream.__qualname__ = _coconut_py_str('StdStream')  #24 (line in Coconut source)
class Inherit(_coconut_union_StdStream, _coconut.collections.namedtuple("Inherit", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

class UseHandle(_coconut_union_StdStream, _coconut.typing.NamedTuple("UseHandle", [("handle", 'T.Any')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('handle',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handle,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class CreatePipe(_coconut_union_StdStream, _coconut.collections.namedtuple("CreatePipe", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class NoStream(_coconut_union_StdStream, _coconut.collections.namedtuple("NoStream", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)



if TYPE_CHECKING:  #24 (line in Coconut source)
    StdStream = Inherit | UseHandle | CreatePipe | NoStream  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union_StdStream.__union_variants__ = (Inherit, UseHandle, CreatePipe, NoStream)  #24 (line in Coconut source)
    _coconut_union_StdStream.__union__ = _coconut_union_StdStream  #24 (line in Coconut source)
    StdStream = _coconut_union_StdStream  #24 (line in Coconut source)

class CreateProcess(_coconut.typing.NamedTuple("CreateProcess", [("cmdspec", 'CmdSpec'), ("cwd", 'Maybe[str]'), ("env", 'Maybe[T.Any]'), ("std_in", 'StdStream'), ("std_out", 'StdStream'), ("std_err", 'StdStream')])):  #34 (line in Coconut source)
    """
    data CreateProcess = CreateProcess {cmdspec, cwd, env, std_in, std_out, std_err}
    -- build one with proc or shell, then change fields with _replace, as
    --  in proc("ls", []) ._replace(cwd=Just("/tmp"))
    """  #46 (line in Coconut source)


    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('cmdspec', 'cwd', 'env', 'std_in', 'std_out', 'std_err')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cmdspec, cwd, env, std_in, std_out, std_err,) = _coconut.data_field_getters(6)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    def __new__(cls, cmdspec: CmdSpec, cwd: Maybe[str]=nothing, env: Maybe[T.Any]=nothing, std_in: StdStream=Inherit(), std_out: StdStream=Inherit(), std_err: StdStream=Inherit()):  #34 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cmdspec, cwd, env, std_in, std_out, std_err))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #34 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def proc(executable: str, args: _coconut.typing.Iterable[str]) -> CreateProcess:  #49 (line in Coconut source)
    """
    proc :: FilePath -> [String] -> CreateProcess
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(CreateProcess)(RawCommand(executable, tuple(args)))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proc)  #49 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def shell(command: str) -> CreateProcess:  #56 (line in Coconut source)
    """
    shell :: String -> CreateProcess
    -- runs command with the system shell
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(CreateProcess)(ShellCommand(command))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shell)  #56 (line in Coconut source)


class ProcessHandle(_coconut.typing.NamedTuple("ProcessHandle", [("popen", '_subprocess.Popen')])):  #64 (line in Coconut source)
    """
    data ProcessHandle
    -- a running (or finished) process
    """  #68 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('popen',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (popen,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

    def __repr__(self) -> str:  #69 (line in Coconut source)
        return "<ProcessHandle " + str(self.popen.pid) + ">"  #69 (line in Coconut source)



def _from_maybe(m: Maybe) -> T.Any:  #72 (line in Coconut source)
    return m.x if (isinstance)(m, Just) else None  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_maybe)  #72 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    def _stream(s: StdStream) -> T.Any:  #76 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #76 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(s: StdStream) -> None:  #76 (line in Coconut source)
        if _coconut.isinstance(s, UseHandle):  #76 (line in Coconut source)
            pass  #76 (line in Coconut source)
        elif _coconut.isinstance(s, CreatePipe):  #76 (line in Coconut source)
            pass  #76 (line in Coconut source)
        elif _coconut.isinstance(s, NoStream):  #76 (line in Coconut source)
            pass  #76 (line in Coconut source)
        elif _coconut.isinstance(s, Inherit):  #76 (line in Coconut source)
            pass  #76 (line in Coconut source)
        else:  #76 (line in Coconut source)
            _coconut.match_must_be_total(s)  #76 (line in Coconut source)

else:  #76 (line in Coconut source)
    @_coconut_mark_as_match  #76 (line in Coconut source)
    def _stream(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #76 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #76 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #76 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #76 (line in Coconut source)
        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_sentinel  #78 (line in Coconut source)
                handle = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_temp_2 = UseHandle  #78 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, _coconut_match_temp_2)):  #78 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_2, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_2)  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                _coconut_match_check_0 = False  #78 (line in Coconut source)
                if not _coconut_match_check_0:  #78 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_sentinel  #78 (line in Coconut source)
                    if _coconut_match_temp_1:  #78 (line in Coconut source)
                        if TYPE_CHECKING:  #78 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_0, UseHandle)  #78 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_0  #78 (line in Coconut source)
                        else:  #78 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_tuple_getitem(_coconut_match_temp_0, _coconut_all_fields)  #78 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_3) >= 1:  #78 (line in Coconut source)
                            _coconut_match_set_name_handle = _coconut_match_temp_3[0]  #78 (line in Coconut source)
                            _coconut_match_temp_4 = (_coconut.len(_coconut_match_temp_3) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_3) <= _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {}) and _coconut_match_temp_3[i] == _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_0, "__match_args__") else _coconut.len(_coconut_match_temp_3) == 1  #78 (line in Coconut source)
                            if _coconut_match_temp_4:  #78 (line in Coconut source)
                                _coconut_match_check_0 = True  #78 (line in Coconut source)
                    if _coconut_match_check_0:  #78 (line in Coconut source)
                        if _coconut_match_set_name_handle is not _coconut_sentinel:  #78 (line in Coconut source)
                            handle = _coconut_match_set_name_handle  #78 (line in Coconut source)

                if not _coconut_match_check_0 and not TYPE_CHECKING:  #78 (line in Coconut source)
                    if not _coconut_match_temp_1:  #78 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_self_match(UseHandle, _coconut_match_temp_0)  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
                    if _coconut_match_check_0:  #78 (line in Coconut source)
                        _coconut_match_check_0 = False  #78 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #78 (line in Coconut source)
                            _coconut_match_set_name_handle = _coconut_sentinel  #78 (line in Coconut source)
                            if _coconut_match_temp_5:  #78 (line in Coconut source)
                                _coconut_match_set_name_handle = _coconut_match_temp_0  #78 (line in Coconut source)
                                _coconut_match_check_0 = True  #78 (line in Coconut source)
                            if _coconut_match_check_0:  #78 (line in Coconut source)
                                if _coconut_match_set_name_handle is not _coconut_sentinel:  #78 (line in Coconut source)
                                    handle = _coconut_match_set_name_handle  #78 (line in Coconut source)

                        if not _coconut_match_check_0:  #78 (line in Coconut source)
                            _coconut_match_set_name_handle = _coconut_sentinel  #78 (line in Coconut source)
                            if not _coconut_match_temp_5:  #78 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut.getattr(UseHandle, '__match_args__', ())  # type: _coconut.typing.Any  #78 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_6) is not _coconut.tuple:  #78 (line in Coconut source)
                                    raise _coconut.TypeError("UseHandle.__match_args__ must be a tuple")  #78 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_6) < 1:  #78 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'UseHandle' only supports %s)" % (_coconut.len(_coconut_match_temp_6),))  #78 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut.getattr(_coconut_match_temp_0, _coconut_match_temp_6[0], _coconut_sentinel)  #78 (line in Coconut source)
                                if _coconut_match_temp_7 is not _coconut_sentinel:  #78 (line in Coconut source)
                                    _coconut_match_set_name_handle = _coconut_match_temp_7  #78 (line in Coconut source)
                                    _coconut_match_check_0 = True  #78 (line in Coconut source)
                            if _coconut_match_check_0:  #78 (line in Coconut source)
                                if _coconut_match_set_name_handle is not _coconut_sentinel:  #78 (line in Coconut source)
                                    handle = _coconut_match_set_name_handle  #78 (line in Coconut source)





            if _coconut_match_check_0:  #78 (line in Coconut source)

                    return handle  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if not TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #79 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], CreatePipe)):  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
                if TYPE_CHECKING:  #79 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_sentinel  #79 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_sentinel  #79 (line in Coconut source)
                if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #79 (line in Coconut source)
                    _coconut_match_temp_10 = CreatePipe  #79 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, _coconut_match_temp_10)):  #79 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_10, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_10)  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    _coconut_match_check_0 = False  #79 (line in Coconut source)
                    if not _coconut_match_check_0:  #79 (line in Coconut source)
                        if _coconut_match_temp_9:  #79 (line in Coconut source)
                            if TYPE_CHECKING:  #79 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_8, CreatePipe)  #79 (line in Coconut source)
                            _coconut_match_temp_11 = (_coconut_tuple_len(_coconut_match_temp_8) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_8) <= _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_8, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_8, i) == _coconut.getattr(_coconut_match_temp_8, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_8, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_8) == 0  #79 (line in Coconut source)
                            if _coconut_match_temp_11:  #79 (line in Coconut source)
                                _coconut_match_check_0 = True  #79 (line in Coconut source)

                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #79 (line in Coconut source)
                        if not _coconut_match_temp_9:  #79 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_self_match(CreatePipe, _coconut_match_temp_8)  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                        if _coconut_match_check_0:  #79 (line in Coconut source)
                            _coconut_match_check_0 = False  #79 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #79 (line in Coconut source)
                                if _coconut_match_temp_12:  #79 (line in Coconut source)
                                    _coconut_match_check_0 = True  #79 (line in Coconut source)

                            if not _coconut_match_check_0:  #79 (line in Coconut source)
                                if not _coconut_match_temp_12:  #79 (line in Coconut source)
                                    _coconut_match_check_0 = True  #79 (line in Coconut source)





            if _coconut_match_check_0:  #79 (line in Coconut source)

                    return _subprocess.PIPE  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], NoStream)):  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
                if TYPE_CHECKING:  #80 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_sentinel  #80 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_sentinel  #80 (line in Coconut source)
                if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_15 = NoStream  #80 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, _coconut_match_temp_15)):  #80 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    _coconut_match_check_0 = False  #80 (line in Coconut source)
                    if not _coconut_match_check_0:  #80 (line in Coconut source)
                        if _coconut_match_temp_14:  #80 (line in Coconut source)
                            if TYPE_CHECKING:  #80 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_13, NoStream)  #80 (line in Coconut source)
                            _coconut_match_temp_16 = (_coconut_tuple_len(_coconut_match_temp_13) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_13, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_13) <= _coconut.len(_coconut.getattr(_coconut_match_temp_13, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_13, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_13, i) == _coconut.getattr(_coconut_match_temp_13, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_13, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_13, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_13) == 0  #80 (line in Coconut source)
                            if _coconut_match_temp_16:  #80 (line in Coconut source)
                                _coconut_match_check_0 = True  #80 (line in Coconut source)

                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #80 (line in Coconut source)
                        if not _coconut_match_temp_14:  #80 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_self_match(NoStream, _coconut_match_temp_13)  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                        if _coconut_match_check_0:  #80 (line in Coconut source)
                            _coconut_match_check_0 = False  #80 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #80 (line in Coconut source)
                                if _coconut_match_temp_17:  #80 (line in Coconut source)
                                    _coconut_match_check_0 = True  #80 (line in Coconut source)

                            if not _coconut_match_check_0:  #80 (line in Coconut source)
                                if not _coconut_match_temp_17:  #80 (line in Coconut source)
                                    _coconut_match_check_0 = True  #80 (line in Coconut source)





            if _coconut_match_check_0:  #80 (line in Coconut source)

                    return _subprocess.DEVNULL  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Inherit)):  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
                if TYPE_CHECKING:  #81 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #81 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_sentinel  #81 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_sentinel  #81 (line in Coconut source)
                if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_temp_20 = Inherit  #81 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, _coconut_match_temp_20)):  #81 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut.getattr(_coconut_match_temp_20, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_20)  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    _coconut_match_check_0 = False  #81 (line in Coconut source)
                    if not _coconut_match_check_0:  #81 (line in Coconut source)
                        if _coconut_match_temp_19:  #81 (line in Coconut source)
                            if TYPE_CHECKING:  #81 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_18, Inherit)  #81 (line in Coconut source)
                            _coconut_match_temp_21 = (_coconut_tuple_len(_coconut_match_temp_18) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_18) <= _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_18, i) == _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_18, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_18) == 0  #81 (line in Coconut source)
                            if _coconut_match_temp_21:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)

                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #81 (line in Coconut source)
                        if not _coconut_match_temp_19:  #81 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_self_match(Inherit, _coconut_match_temp_18)  #81 (line in Coconut source)
                            _coconut_match_check_0 = True  #81 (line in Coconut source)
                        if _coconut_match_check_0:  #81 (line in Coconut source)
                            _coconut_match_check_0 = False  #81 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #81 (line in Coconut source)
                                if _coconut_match_temp_22:  #81 (line in Coconut source)
                                    _coconut_match_check_0 = True  #81 (line in Coconut source)

                            if not _coconut_match_check_0:  #81 (line in Coconut source)
                                if not _coconut_match_temp_22:  #81 (line in Coconut source)
                                    _coconut_match_check_0 = True  #81 (line in Coconut source)





            if _coconut_match_check_0:  #81 (line in Coconut source)

                    return None  #81 (line in Coconut source)



        if _coconut_match_check_0 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stream:', _coconut_match_args)  #76 (line in Coconut source)




if TYPE_CHECKING:  #84 (line in Coconut source)
    def _command(spec: CmdSpec) -> _coconut.typing.Union[str, T.List[str]]:  #84 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #84 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(spec: CmdSpec) -> None:  #84 (line in Coconut source)
        if _coconut.isinstance(spec, ShellCommand):  #84 (line in Coconut source)
            pass  #84 (line in Coconut source)
        elif _coconut.isinstance(spec, RawCommand):  #84 (line in Coconut source)
            pass  #84 (line in Coconut source)
        else:  #84 (line in Coconut source)
            _coconut.match_must_be_total(spec)  #84 (line in Coconut source)

else:  #84 (line in Coconut source)
    @_coconut_mark_as_match  #84 (line in Coconut source)
    def _command(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #84 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #84 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #84 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
        if not _coconut_match_check_1:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_sentinel  #86 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_sentinel  #86 (line in Coconut source)
                command = _coconut_sentinel  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_25 = ShellCommand  #86 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_23, _coconut_match_temp_25)):  #86 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut.getattr(_coconut_match_temp_25, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_25)  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                _coconut_match_check_1 = False  #86 (line in Coconut source)
                if not _coconut_match_check_1:  #86 (line in Coconut source)
                    _coconut_match_set_name_command = _coconut_sentinel  #86 (line in Coconut source)
                    if _coconut_match_temp_24:  #86 (line in Coconut source)
                        if TYPE_CHECKING:  #86 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_23, ShellCommand)  #86 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_23  #86 (line in Coconut source)
                        else:  #86 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_tuple_getitem(_coconut_match_temp_23, _coconut_all_fields)  #86 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_26) >= 1:  #86 (line in Coconut source)
                            _coconut_match_set_name_command = _coconut_match_temp_26[0]  #86 (line in Coconut source)
                            _coconut_match_temp_27 = (_coconut.len(_coconut_match_temp_26) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_23, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_26) <= _coconut.len(_coconut.getattr(_coconut_match_temp_23, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_23, "_coconut_data_defaults", {}) and _coconut_match_temp_26[i] == _coconut.getattr(_coconut_match_temp_23, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_23, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_23, "__match_args__") else _coconut.len(_coconut_match_temp_26) == 1  #86 (line in Coconut source)
                            if _coconut_match_temp_27:  #86 (line in Coconut source)
                                _coconut_match_check_1 = True  #86 (line in Coconut source)
                    if _coconut_match_check_1:  #86 (line in Coconut source)
                        if _coconut_match_set_name_command is not _coconut_sentinel:  #86 (line in Coconut source)
                            command = _coconut_match_set_name_command  #86 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #86 (line in Coconut source)
                    if not _coconut_match_temp_24:  #86 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_self_match(ShellCommand, _coconut_match_temp_23)  #86 (line in Coconut source)
                        _coconut_match_check_1 = True  #86 (line in Coconut source)
                    if _coconut_match_check_1:  #86 (line in Coconut source)
                        _coconut_match_check_1 = False  #86 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #86 (line in Coconut source)
                            _coconut_match_set_name_command = _coconut_sentinel  #86 (line in Coconut source)
                            if _coconut_match_temp_28:  #86 (line in Coconut source)
                                _coconut_match_set_name_command = _coconut_match_temp_23  #86 (line in Coconut source)
                                _coconut_match_check_1 = True  #86 (line in Coconut source)
                            if _coconut_match_check_1:  #86 (line in Coconut source)
                                if _coconut_match_set_name_command is not _coconut_sentinel:  #86 (line in Coconut source)
                                    command = _coconut_match_set_name_command  #86 (line in Coconut source)

                        if not _coconut_match_check_1:  #86 (line in Coconut source)
                            _coconut_match_set_name_command = _coconut_sentinel  #86 (line in Coconut source)
                            if not _coconut_match_temp_28:  #86 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut.getattr(ShellCommand, '__match_args__', ())  # type: _coconut.typing.Any  #86 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_29) is not _coconut.tuple:  #86 (line in Coconut source)
                                    raise _coconut.TypeError("ShellCommand.__match_args__ must be a tuple")  #86 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_29) < 1:  #86 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'ShellCommand' only supports %s)" % (_coconut.len(_coconut_match_temp_29),))  #86 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut.getattr(_coconut_match_temp_23, _coconut_match_temp_29[0], _coconut_sentinel)  #86 (line in Coconut source)
                                if _coconut_match_temp_30 is not _coconut_sentinel:  #86 (line in Coconut source)
                                    _coconut_match_set_name_command = _coconut_match_temp_30  #86 (line in Coconut source)
                                    _coconut_match_check_1 = True  #86 (line in Coconut source)
                            if _coconut_match_check_1:  #86 (line in Coconut source)
                                if _coconut_match_set_name_command is not _coconut_sentinel:  #86 (line in Coconut source)
                                    command = _coconut_match_set_name_command  #86 (line in Coconut source)





            if _coconut_match_check_1:  #86 (line in Coconut source)

                    return command  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], RawCommand)):  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
                if TYPE_CHECKING:  #87 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_sentinel  #87 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_sentinel  #87 (line in Coconut source)
                    executable = _coconut_sentinel  #87 (line in Coconut source)
                    args = _coconut_sentinel  #87 (line in Coconut source)
                if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_33 = RawCommand  #87 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_31, _coconut_match_temp_33)):  #87 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut.getattr(_coconut_match_temp_33, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_33)  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_1 = True  #87 (line in Coconut source)
                if _coconut_match_check_1:  #87 (line in Coconut source)
                    _coconut_match_check_1 = False  #87 (line in Coconut source)
                    if not _coconut_match_check_1:  #87 (line in Coconut source)
                        _coconut_match_set_name_executable = _coconut_sentinel  #87 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_sentinel  #87 (line in Coconut source)
                        if _coconut_match_temp_32:  #87 (line in Coconut source)
                            if TYPE_CHECKING:  #87 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_31, RawCommand)  #87 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_temp_31  #87 (line in Coconut source)
                            else:  #87 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_tuple_getitem(_coconut_match_temp_31, _coconut_all_fields)  #87 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_34) >= 2:  #87 (line in Coconut source)
                                _coconut_match_set_name_executable = _coconut_match_temp_34[0]  #87 (line in Coconut source)
                                _coconut_match_set_name_args = _coconut_match_temp_34[1]  #87 (line in Coconut source)
                                _coconut_match_temp_35 = (_coconut.len(_coconut_match_temp_34) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_31, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_34) <= _coconut.len(_coconut.getattr(_coconut_match_temp_31, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_31, "_coconut_data_defaults", {}) and _coconut_match_temp_34[i] == _coconut.getattr(_coconut_match_temp_31, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_31, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_31, "__match_args__") else _coconut.len(_coconut_match_temp_34) == 2  #87 (line in Coconut source)
                                if _coconut_match_temp_35:  #87 (line in Coconut source)
                                    _coconut_match_check_1 = True  #87 (line in Coconut source)
                        if _coconut_match_check_1:  #87 (line in Coconut source)
                            if _coconut_match_set_name_executable is not _coconut_sentinel:  #87 (line in Coconut source)
                                executable = _coconut_match_set_name_executable  #87 (line in Coconut source)
                            if _coconut_match_set_name_args is not _coconut_sentinel:  #87 (line in Coconut source)
                                args = _coconut_match_set_name_args  #87 (line in Coconut source)

                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #87 (line in Coconut source)
                        if not _coconut_match_temp_32:  #87 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_self_match(RawCommand, _coconut_match_temp_31)  #87 (line in Coconut source)
                            _coconut_match_check_1 = True  #87 (line in Coconut source)
                        if _coconut_match_check_1:  #87 (line in Coconut source)
                            _coconut_match_check_1 = False  #87 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #87 (line in Coconut source)
                                if _coconut_match_temp_36:  #87 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'RawCommand' only supports 1)")  #87 (line in Coconut source)
                                    _coconut_match_check_1 = True  #87 (line in Coconut source)

                            if not _coconut_match_check_1:  #87 (line in Coconut source)
                                _coconut_match_set_name_executable = _coconut_sentinel  #87 (line in Coconut source)
                                _coconut_match_set_name_args = _coconut_sentinel  #87 (line in Coconut source)
                                if not _coconut_match_temp_36:  #87 (line in Coconut source)
                                    _coconut_match_temp_37 = _coconut.getattr(RawCommand, '__match_args__', ())  # type: _coconut.typing.Any  #87 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_37) is not _coconut.tuple:  #87 (line in Coconut source)
                                        raise _coconut.TypeError("RawCommand.__match_args__ must be a tuple")  #87 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_37) < 2:  #87 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'RawCommand' only supports %s)" % (_coconut.len(_coconut_match_temp_37),))  #87 (line in Coconut source)
                                    _coconut_match_temp_38 = _coconut.getattr(_coconut_match_temp_31, _coconut_match_temp_37[0], _coconut_sentinel)  #87 (line in Coconut source)
                                    _coconut_match_temp_39 = _coconut.getattr(_coconut_match_temp_31, _coconut_match_temp_37[1], _coconut_sentinel)  #87 (line in Coconut source)
                                    if (_coconut_match_temp_38 is not _coconut_sentinel) and (_coconut_match_temp_39 is not _coconut_sentinel):  #87 (line in Coconut source)
                                        _coconut_match_set_name_executable = _coconut_match_temp_38  #87 (line in Coconut source)
                                        _coconut_match_set_name_args = _coconut_match_temp_39  #87 (line in Coconut source)
                                        _coconut_match_check_1 = True  #87 (line in Coconut source)
                                if _coconut_match_check_1:  #87 (line in Coconut source)
                                    if _coconut_match_set_name_executable is not _coconut_sentinel:  #87 (line in Coconut source)
                                        executable = _coconut_match_set_name_executable  #87 (line in Coconut source)
                                    if _coconut_match_set_name_args is not _coconut_sentinel:  #87 (line in Coconut source)
                                        args = _coconut_match_set_name_args  #87 (line in Coconut source)





            if _coconut_match_check_1:  #87 (line in Coconut source)

                    return [executable, *args]  #87 (line in Coconut source)



        if _coconut_match_check_1 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _command:', _coconut_match_args)  #84 (line in Coconut source)




@_coconut_tco  #90 (line in Coconut source)
def _popen(cp: CreateProcess, **kwargs: T.Any) -> _subprocess.Popen:  #90 (line in Coconut source)
    return _coconut_tail_call_of(_subprocess.Popen)(_command(cp.cmdspec), shell=(isinstance)(cp.cmdspec, ShellCommand), cwd=_from_maybe(cp.cwd), env=((lambda e: None if e is None else dict(e)))(_from_maybe(cp.env)), text=True, **({"stdin": _stream(cp.std_in), "stdout": _stream(cp.std_out), "stderr": _stream(cp.std_err)} | kwargs))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_popen)  #90 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _maybe_pipe(pipe: T.Any) -> Maybe:  #101 (line in Coconut source)
    if pipe is None:  #102 (line in Coconut source)
        return nothing  #102 (line in Coconut source)
    return _coconut_tail_call_of(Just)(pipe)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_pipe)  #101 (line in Coconut source)


def _create_process(cp: CreateProcess) -> (_coconut.typing.Tuple[Maybe, Maybe, Maybe, ProcessHandle]):  #105 (line in Coconut source)
    _coconut_where_p_0 = _popen(cp)  #107 (line in Coconut source)


    return (_maybe_pipe(_coconut_where_p_0.stdin), _maybe_pipe(_coconut_where_p_0.stdout), _maybe_pipe(_coconut_where_p_0.stderr), ProcessHandle(_coconut_where_p_0))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_create_process)  #105 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def createProcess(cp: CreateProcess) -> IO[(_coconut.typing.Tuple[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle])]:  #110 (line in Coconut source)
    """
    createProcess :: CreateProcess -> IO (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle)
    -- starts the process; each Handle is Just for a stream that's a CreatePipe
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _create_process(cp))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createProcess)  #110 (line in Coconut source)


def _cleanup(handles: (_coconut.typing.Tuple[Maybe, Maybe, Maybe, ProcessHandle])) -> T.Tuple[()]:  #118 (line in Coconut source)
    consume((h.x.close() for h in handles[:3] if (isinstance)(h, Just)))  #119 (line in Coconut source)
    popen = handles[3].popen  #120 (line in Coconut source)
    if popen.poll() is None:  #121 (line in Coconut source)
        popen.terminate()  #122 (line in Coconut source)
        popen.wait()  #123 (line in Coconut source)
    return ()  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cleanup)  #118 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def cleanupProcess(handles: (_coconut.typing.Tuple[Maybe, Maybe, Maybe, ProcessHandle])) -> IO[Unit]:  #127 (line in Coconut source)
    """
    cleanupProcess :: (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle) -> IO ()
    -- closes the pipes and terminates the process if it's still running
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _cleanup(handles))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cleanupProcess)  #127 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def withCreateProcess(cp: CreateProcess, action: _coconut.typing.Callable[[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle], IO[_coconut_typevar_R_0]]) -> IO[_coconut_typevar_R_0]:  #135 (line in Coconut source)
    """
    withCreateProcess :: CreateProcess -> (Maybe Handle -> Maybe Handle -> Maybe Handle -> ProcessHandle -> IO a) -> IO a
    -- runs action on a new process, cleaning it up afterwards (even if
    --  action raises)
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(createProcess(cp), cleanupProcess, lambda handles: action(*handles))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCreateProcess)  #135 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def spawnProcess(executable: str, args: _coconut.typing.Iterable[str]) -> IO[ProcessHandle]:  #146 (line in Coconut source)
    """
    spawnProcess :: FilePath -> [String] -> IO ProcessHandle
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ProcessHandle(_popen(proc(executable, args))))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnProcess)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def spawnCommand(command: str) -> IO[ProcessHandle]:  #153 (line in Coconut source)
    """
    spawnCommand :: String -> IO ProcessHandle
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ProcessHandle(_popen(shell(command))))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnCommand)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _exit_code(code: int) -> ExitCode:  #160 (line in Coconut source)
    if code == 0:  #161 (line in Coconut source)
        return _coconut_tail_call_of(ExitSuccess)()  #161 (line in Coconut source)
    return _coconut_tail_call_of(ExitFailure)(code)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exit_code)  #160 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def waitForProcess(ph: ProcessHandle) -> IO[ExitCode]:  #164 (line in Coconut source)
    """
    waitForProcess :: ProcessHandle -> IO ExitCode
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _exit_code(ph.popen.wait()))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitForProcess)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def getProcessExitCode(ph: ProcessHandle) -> IO[Maybe[ExitCode]]:  #171 (line in Coconut source)
    """
    getProcessExitCode :: ProcessHandle -> IO (Maybe ExitCode)
    -- Nothing while the process is still running
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ((lambda code: nothing if code is None else Just(_exit_code(code))))(ph.popen.poll()))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getProcessExitCode)  #171 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def terminateProcess(ph: ProcessHandle) -> IO[Unit]:  #179 (line in Coconut source)
    """
    terminateProcess :: ProcessHandle -> IO ()
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: ph.popen.terminate()))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(terminateProcess)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def getPid(ph: ProcessHandle) -> IO[Maybe[int]]:  #186 (line in Coconut source)
    """
    getPid :: ProcessHandle -> IO (Maybe Pid)
    -- Nothing once the process has finished
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: nothing if ph.popen.poll() is not None else Just(ph.popen.pid))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPid)  #186 (line in Coconut source)


def _describe(cp: CreateProcess) -> str:  #194 (line in Coconut source)
    _coconut_case_match_to_0 = cp.cmdspec  #194 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #195 (line in Coconut source)
    if TYPE_CHECKING:  #195 (line in Coconut source)
        command = _coconut_sentinel  #195 (line in Coconut source)
    _coconut_match_temp_40 = ShellCommand  #195 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_40)):  #195 (line in Coconut source)
        _coconut_match_temp_41 = _coconut.getattr(_coconut_match_temp_40, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_40)  #195 (line in Coconut source)
        _coconut_case_match_check_0 = True  #195 (line in Coconut source)
    if _coconut_case_match_check_0:  #195 (line in Coconut source)
        _coconut_case_match_check_0 = False  #195 (line in Coconut source)
        if not _coconut_case_match_check_0:  #195 (line in Coconut source)
            _coconut_match_set_name_command = _coconut_sentinel  #195 (line in Coconut source)
            if _coconut_match_temp_41:  #195 (line in Coconut source)
                if TYPE_CHECKING:  #195 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_0, ShellCommand)  #195 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_case_match_to_0  #195 (line in Coconut source)
                else:  #195 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #195 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_42) >= 1:  #195 (line in Coconut source)
                    _coconut_match_set_name_command = _coconut_match_temp_42[0]  #195 (line in Coconut source)
                    _coconut_match_temp_43 = (_coconut.len(_coconut_match_temp_42) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_42) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_42[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_42) == 1  #195 (line in Coconut source)
                    if _coconut_match_temp_43:  #195 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #195 (line in Coconut source)
            if _coconut_case_match_check_0:  #195 (line in Coconut source)
                if _coconut_match_set_name_command is not _coconut_sentinel:  #195 (line in Coconut source)
                    command = _coconut_match_set_name_command  #195 (line in Coconut source)

        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #195 (line in Coconut source)
            if not _coconut_match_temp_41:  #195 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_self_match(ShellCommand, _coconut_case_match_to_0)  #195 (line in Coconut source)
                _coconut_case_match_check_0 = True  #195 (line in Coconut source)
            if _coconut_case_match_check_0:  #195 (line in Coconut source)
                _coconut_case_match_check_0 = False  #195 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #195 (line in Coconut source)
                    _coconut_match_set_name_command = _coconut_sentinel  #195 (line in Coconut source)
                    if _coconut_match_temp_44:  #195 (line in Coconut source)
                        _coconut_match_set_name_command = _coconut_case_match_to_0  #195 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #195 (line in Coconut source)
                    if _coconut_case_match_check_0:  #195 (line in Coconut source)
                        if _coconut_match_set_name_command is not _coconut_sentinel:  #195 (line in Coconut source)
                            command = _coconut_match_set_name_command  #195 (line in Coconut source)

                if not _coconut_case_match_check_0:  #195 (line in Coconut source)
                    _coconut_match_set_name_command = _coconut_sentinel  #195 (line in Coconut source)
                    if not _coconut_match_temp_44:  #195 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut.getattr(ShellCommand, '__match_args__', ())  # type: _coconut.typing.Any  #195 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_45) is not _coconut.tuple:  #195 (line in Coconut source)
                            raise _coconut.TypeError("ShellCommand.__match_args__ must be a tuple")  #195 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_45) < 1:  #195 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'ShellCommand' only supports %s)" % (_coconut.len(_coconut_match_temp_45),))  #195 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_45[0], _coconut_sentinel)  #195 (line in Coconut source)
                        if _coconut_match_temp_46 is not _coconut_sentinel:  #195 (line in Coconut source)
                            _coconut_match_set_name_command = _coconut_match_temp_46  #195 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #195 (line in Coconut source)
                    if _coconut_case_match_check_0:  #195 (line in Coconut source)
                        if _coconut_match_set_name_command is not _coconut_sentinel:  #195 (line in Coconut source)
                            command = _coconut_match_set_name_command  #195 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #195 (line in Coconut source)
        return command  #195 (line in Coconut source)
    return " ".join((cp.cmdspec.executable,) + cp.cmdspec.args)  # type: ignore  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_describe)  #194 (line in Coconut source)


def _run(cp: CreateProcess, stdin: str) -> (_coconut.typing.Tuple[ExitCode, str, str]):  #199 (line in Coconut source)
    _coconut_where_p_1 = _popen(cp, stdin=_subprocess.PIPE, stdout=_subprocess.PIPE, stderr=_subprocess.PIPE)  #201 (line in Coconut source)
    _coconut_where_out_0, _coconut_where_err_0 = _coconut_where_p_1.communicate(stdin)  #202 (line in Coconut source)


    return (_exit_code(_coconut_where_p_1.returncode), _coconut_where_out_0 or "", _coconut_where_err_0 or "")  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #199 (line in Coconut source)


def _check(name: str, cp: CreateProcess, code: ExitCode) -> T.Tuple[()]:  #205 (line in Coconut source)
    _coconut_match_to_0 = code  #206 (line in Coconut source)
    _coconut_match_check_2 = False  #206 (line in Coconut source)
    if TYPE_CHECKING:  #206 (line in Coconut source)
        _coconut_match_temp_47 = False  # type: _coconut.bool  #206 (line in Coconut source)
        n = _coconut_sentinel  #206 (line in Coconut source)
    _coconut_match_temp_48 = ExitFailure  #206 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_0, _coconut_match_temp_48)):  #206 (line in Coconut source)
        _coconut_match_temp_49 = _coconut.getattr(_coconut_match_temp_48, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_48)  #206 (line in Coconut source)
        _coconut_match_check_2 = True  #206 (line in Coconut source)
    if _coconut_match_check_2:  #206 (line in Coconut source)
        _coconut_match_check_2 = False  #206 (line in Coconut source)
        if not _coconut_match_check_2 and not TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #206 (line in Coconut source)
            if _coconut_match_temp_49:  #206 (line in Coconut source)
                if TYPE_CHECKING:  #206 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_to_0  #206 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #206 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_50) >= 1:  #206 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_50[0]  #206 (line in Coconut source)
                    _coconut_match_temp_51 = (_coconut.len(_coconut_match_temp_50) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_50) <= _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_50[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_50) == 1  #206 (line in Coconut source)
                    if _coconut_match_temp_51:  #206 (line in Coconut source)
                        _coconut_match_check_2 = True  #206 (line in Coconut source)
            if _coconut_match_check_2:  #206 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #206 (line in Coconut source)
                    n = _coconut_match_set_name_n  #206 (line in Coconut source)

        if not _coconut_match_check_2:  #206 (line in Coconut source)
            if not _coconut_match_temp_49:  #206 (line in Coconut source)
                if TYPE_CHECKING:  #206 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_match_to_0, ExitFailure)  #206 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_self_match(ExitFailure, _coconut_match_to_0)  #206 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_self_match(ExitFailure, _coconut_match_to_0)  #206 (line in Coconut source)
                _coconut_match_check_2 = True  #206 (line in Coconut source)
            if _coconut_match_check_2:  #206 (line in Coconut source)
                _coconut_match_check_2 = False  #206 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #206 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #206 (line in Coconut source)
                    if _coconut_match_temp_47:  #206 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_to_0  #206 (line in Coconut source)
                        _coconut_match_check_2 = True  #206 (line in Coconut source)
                    if _coconut_match_check_2:  #206 (line in Coconut source)
                        if _coconut_match_set_name_n is not _coconut_sentinel:  #206 (line in Coconut source)
                            n = _coconut_match_set_name_n  #206 (line in Coconut source)

                if not _coconut_match_check_2:  #206 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #206 (line in Coconut source)
                    if not _coconut_match_temp_47:  #206 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut.getattr(ExitFailure, '__match_args__', ())  # type: _coconut.typing.Any  #206 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_52) is not _coconut.tuple:  #206 (line in Coconut source)
                            raise _coconut.TypeError("ExitFailure.__match_args__ must be a tuple")  #206 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_52) < 1:  #206 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'ExitFailure' only supports %s)" % (_coconut.len(_coconut_match_temp_52),))  #206 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_52[0], _coconut_sentinel)  #206 (line in Coconut source)
                        if _coconut_match_temp_53 is not _coconut_sentinel:  #206 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_53  #206 (line in Coconut source)
                            _coconut_match_check_2 = True  #206 (line in Coconut source)
                    if _coconut_match_check_2:  #206 (line in Coconut source)
                        if _coconut_match_set_name_n is not _coconut_sentinel:  #206 (line in Coconut source)
                            n = _coconut_match_set_name_n  #206 (line in Coconut source)




    if _coconut_match_check_2:  #206 (line in Coconut source)
        raise OSError("{_coconut_format_0}: {_coconut_format_1} (exit {_coconut_format_2}): failed".format(_coconut_format_0=(name), _coconut_format_1=(_describe(cp)), _coconut_format_2=(n)))  #207 (line in Coconut source)
    return ()  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #205 (line in Coconut source)


def _read(cp: CreateProcess, stdin: str) -> str:  #211 (line in Coconut source)
    _coconut_where_p_2 = _popen(cp, stdin=_subprocess.PIPE, stdout=_subprocess.PIPE)  #213 (line in Coconut source)
    _coconut_where_out_1 = _coconut_where_p_2.communicate(stdin)[0]  #214 (line in Coconut source)


    return ident(_coconut_where_out_1 or "", side_effect=lambda _: _check("readCreateProcess", cp, _exit_code(_coconut_where_p_2.returncode)))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #211 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def readCreateProcessWithExitCode(cp: CreateProcess, stdin: str) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #217 (line in Coconut source)
    """
    readCreateProcessWithExitCode :: CreateProcess -> String -> IO (ExitCode, String, String)
    -- runs the process with stdin as its input, returning its exit code,
    --  output, and error output
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run(cp, stdin))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readCreateProcessWithExitCode)  #217 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def readProcessWithExitCode(executable: str, args: _coconut.typing.Iterable[str], stdin: str) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #226 (line in Coconut source)
    """
    readProcessWithExitCode :: FilePath -> [String] -> String -> IO (ExitCode, String, String)
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(readCreateProcessWithExitCode)(proc(executable, args), stdin)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessWithExitCode)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def readCreateProcess(cp: CreateProcess, stdin: str) -> IO[str]:  #233 (line in Coconut source)
    """
    readCreateProcess :: CreateProcess -> String -> IO String
    -- runs the process with stdin as its input, returning its output (its
    --  error output goes wherever std_err says); raises an IOError if it
    --  exits with a failure code
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read(cp, stdin))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readCreateProcess)  #233 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def readProcess(executable: str, args: _coconut.typing.Iterable[str], stdin: str) -> IO[str]:  #243 (line in Coconut source)
    """
    readProcess :: FilePath -> [String] -> String -> IO String
    -- e.g. unIO(readProcess("tr", ["a-z", "A-Z"], "hi")) == "HI"
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(readCreateProcess)(proc(executable, args), stdin)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcess)  #243 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _call(name: str, cp: CreateProcess) -> T.Tuple[()]:  #251 (line in Coconut source)
    return _coconut_tail_call_of(_check)(name, cp, _exit_code(_popen(cp).wait()))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #251 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def callProcess(executable: str, args: _coconut.typing.Iterable[str]) -> IO[Unit]:  #255 (line in Coconut source)
    """
    callProcess :: FilePath -> [String] -> IO ()
    -- runs a command and waits for it; raises an IOError if it fails
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _call("callProcess", proc(executable, args)))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callProcess)  #255 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def callCommand(command: str) -> IO[Unit]:  #263 (line in Coconut source)
    """
    callCommand :: String -> IO ()
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _call("callCommand", shell(command)))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callCommand)  #263 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def system(command: str) -> IO[ExitCode]:  #270 (line in Coconut source)
    """
    system :: String -> IO ExitCode
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _exit_code(_popen(shell(command)).wait()))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(system)  #270 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def rawSystem(executable: str, args: _coconut.typing.Iterable[str]) -> IO[ExitCode]:  #277 (line in Coconut source)
    """
    rawSystem :: String -> [String] -> IO ExitCode
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _exit_code(_popen(proc(executable, args)).wait()))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawSystem)  #277 (line in Coconut source)


__all__ = ["CmdSpec", "ShellCommand", "RawCommand", "StdStream", "Inherit", "UseHandle", "CreatePipe", "NoStream", "CreateProcess", "proc", "shell", "ProcessHandle", "createProcess", "cleanupProcess", "withCreateProcess", "spawnProcess", "spawnCommand", "waitForProcess", "getProcessExitCode", "terminateProcess", "getPid", "readCreateProcessWithExitCode", "readProcessWithExitCode", "readCreateProcess", "readProcess", "callProcess", "callCommand", "system", "rawSystem"]  #284 (line in Coconut source)
