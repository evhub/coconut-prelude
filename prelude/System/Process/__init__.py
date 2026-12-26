#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef4547a

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_CmdSpec = _coconut.class_named(_coconut_py_str('CmdSpec'))(_coconut_union_CmdSpec)  #21 (line in Coconut source)
class ShellCommand(_coconut_union_CmdSpec, _coconut.NamedTuple("ShellCommand", [("command", 'str')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('command',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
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
class RawCommand(_coconut_union_CmdSpec, _coconut.NamedTuple("RawCommand", [("executable", 'str'), ("args", 'T.Tuple[str, ...]')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('executable', 'args')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_StdStream = _coconut.class_named(_coconut_py_str('StdStream'))(_coconut_union_StdStream)  #29 (line in Coconut source)
class Inherit(_coconut_union_StdStream, _coconut.collections.namedtuple("Inherit", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class UseHandle(_coconut_union_StdStream, _coconut.NamedTuple("UseHandle", [("handle", 'T.Any')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('handle',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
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

class CreateProcess(_coconut.NamedTuple("CreateProcess", [("cmdspec", 'CmdSpec'), ("cwd", 'Maybe[str]'), ("env", 'Maybe[T.Any]'), ("std_in", 'StdStream'), ("std_out", 'StdStream'), ("std_err", 'StdStream'), ("close_fds", 'bool'), ("create_group", 'bool'), ("new_session", 'bool'), ("child_group", 'Maybe[int]'), ("child_user", 'Maybe[int]')])):  #39 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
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


class ProcessHandle(_coconut.NamedTuple("ProcessHandle", [("popen", '_subprocess.Popen')])):  #76 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('case def _stream', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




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
            raise _coconut_FunctionMatchError('case def _command', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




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
    _coconut_where_p_0 = _popen(cp)  #144 (line in Coconut source)


    return (  #138 (line in Coconut source)
        _maybe_pipe(_coconut_where_p_0.stdin),  #139 (line in Coconut source)
        _maybe_pipe(_coconut_where_p_0.stdout),  #140 (line in Coconut source)
        _maybe_pipe(_coconut_where_p_0.stderr),  #141 (line in Coconut source)
        ProcessHandle(_coconut_where_p_0))  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_create_process)  #137 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def createProcess(  #147 (line in Coconut source)
    cp: CreateProcess  #148 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle])]:  #149 (line in Coconut source)
    """
    createProcess :: CreateProcess -> IO (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle)
    -- starts the process; each Handle is Just for a stream that's a CreatePipe
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _create_process(cp))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createProcess)  #147 (line in Coconut source)


def _cleanup(handles: (_coconut.typing.Tuple[Maybe, Maybe, Maybe, ProcessHandle])) -> (_coconut.typing.Tuple[()]):  #157 (line in Coconut source)
    consume((h.x.close() for h in handles[:3] if (isinstance)(h, Just)))  #158 (line in Coconut source)
    popen = handles[3].popen  #159 (line in Coconut source)
    if popen.poll() is None:  #160 (line in Coconut source)
        popen.terminate()  #161 (line in Coconut source)
        popen.wait()  #162 (line in Coconut source)
    return ()  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cleanup)  #157 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def cleanupProcess(handles: (_coconut.typing.Tuple[Maybe, Maybe, Maybe, ProcessHandle])) -> IO[Unit]:  #166 (line in Coconut source)
    """
    cleanupProcess :: (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle) -> IO ()
    -- closes the pipes and terminates the process if it's still running
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _cleanup(handles))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cleanupProcess)  #166 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def withCreateProcess(  #174 (line in Coconut source)
    cp: CreateProcess,  #175 (line in Coconut source)
    action: _coconut.typing.Callable[[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle], IO[_coconut_typevar_R_0]]  #176 (line in Coconut source)
    ) -> IO[_coconut_typevar_R_0]:  #177 (line in Coconut source)
    """
    withCreateProcess :: CreateProcess -> (Maybe Handle -> Maybe Handle -> Maybe Handle -> ProcessHandle -> IO a) -> IO a
    -- runs action on a new process, cleaning it up afterwards (even if
    --  action raises)
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(createProcess(cp), cleanupProcess, lambda handles: action(*handles))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCreateProcess)  #174 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def createProcess_(  #186 (line in Coconut source)
    name: str,  #187 (line in Coconut source)
    cp: CreateProcess  #188 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Maybe[T.Any], Maybe[T.Any], Maybe[T.Any], ProcessHandle])]:  #189 (line in Coconut source)
    """
    createProcess_ :: String -> CreateProcess -> IO (Maybe Handle, Maybe Handle, Maybe Handle, ProcessHandle)
    -- createProcess, with the name of the function that's calling it
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(createProcess)(cp)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createProcess_)  #186 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def runProcess(  #197 (line in Coconut source)
    executable: str,  #198 (line in Coconut source)
    args: _coconut.typing.Iterable[str],  #199 (line in Coconut source)
    cwd: Maybe[str],  #200 (line in Coconut source)
    env: Maybe[T.Any],  #201 (line in Coconut source)
    std_in: Maybe[T.Any],  #202 (line in Coconut source)
    std_out: Maybe[T.Any],  #203 (line in Coconut source)
    std_err: Maybe[T.Any]  #204 (line in Coconut source)
    ) -> IO[ProcessHandle]:  #205 (line in Coconut source)
    """
    runProcess :: FilePath -> [String] -> Maybe FilePath -> Maybe [(String, String)] -> Maybe Handle -> Maybe Handle -> Maybe Handle -> IO ProcessHandle
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ProcessHandle(_popen(  #209 (line in Coconut source)
        proc(executable, args)._replace(  #210 (line in Coconut source)
            cwd=cwd,  #211 (line in Coconut source)
            env=env,  #212 (line in Coconut source)
            std_in=_given(std_in),  #213 (line in Coconut source)
            std_out=_given(std_out),  #214 (line in Coconut source)
            std_err=_given(std_err)))))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProcess)  #197 (line in Coconut source)


def _given(handle: Maybe[T.Any]) -> StdStream:  #220 (line in Coconut source)
    return UseHandle(handle.x) if (isinstance)(handle, Just) else Inherit()  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_given)  #220 (line in Coconut source)


def _interactive(cp: CreateProcess) -> (_coconut.typing.Tuple[T.Any, T.Any, T.Any, ProcessHandle]):  #224 (line in Coconut source)
    _coconut_where_p_1 = _popen(  #226 (line in Coconut source)
        cp._replace(std_in=CreatePipe(), std_out=CreatePipe(), std_err=CreatePipe()))  #227 (line in Coconut source)


    return (_coconut_where_p_1.stdin, _coconut_where_p_1.stdout, _coconut_where_p_1.stderr, ProcessHandle(_coconut_where_p_1))  #225 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interactive)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def runInteractiveProcess(  #231 (line in Coconut source)
    executable: str,  #232 (line in Coconut source)
    args: _coconut.typing.Iterable[str],  #233 (line in Coconut source)
    cwd: Maybe[str],  #234 (line in Coconut source)
    env: Maybe[T.Any]  #235 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[T.Any, T.Any, T.Any, ProcessHandle])]:  #236 (line in Coconut source)
    """
    runInteractiveProcess :: FilePath -> [String] -> Maybe FilePath -> Maybe [(String, String)] -> IO (Handle, Handle, Handle, ProcessHandle)
    -- starts a process with pipes to its input, output, and error output
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _interactive(proc(executable, args)._replace(cwd=cwd, env=env)))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInteractiveProcess)  #231 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def runInteractiveCommand(command: str) -> IO[(_coconut.typing.Tuple[T.Any, T.Any, T.Any, ProcessHandle])]:  #244 (line in Coconut source)
    """
    runInteractiveCommand :: String -> IO (Handle, Handle, Handle, ProcessHandle)
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _interactive(shell(command)))  #248 (line in Coconut source)


#: createPipeFd :: IO (FD, FD)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInteractiveCommand)  #244 (line in Coconut source)


createPipeFd: IO[(_coconut.typing.Tuple[int, int])] = IO(_os.pipe)  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)

#: createPipe :: IO (Handle, Handle)
#: -- a new pipe's (read end, write end)
if TYPE_CHECKING:  #256 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((open(r), open(w, "w"))) for [r, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #257 (line in Coconut source)
else:  #256 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #256 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #256 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #256 (line in Coconut source)
            r = _coconut_sentinel  #256 (line in Coconut source)
            w = _coconut_sentinel  #256 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #256 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #256 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((r, w))', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_args[0]  #256 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #256 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((r, w))', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_match_temp_12[0]  #256 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_match_temp_12[1]  #256 (line in Coconut source)
        if _coconut_match_kwargs:  #256 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((r, w))', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)
        r = _coconut_match_set_name_r  #256 (line in Coconut source)
        w = _coconut_match_set_name_w  #256 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #256 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #256 (line in Coconut source)
        return (open(r), open(w, "w"))  #257 (line in Coconut source)

createPipe: IO[(_coconut.typing.Tuple[T.Any, T.Any])] = createPipeFd.__fmap__(  #256 (line in Coconut source)
    ((lambda _coconut_lambda_arg_0: ([((open(r), open(w, "w"))) for [r, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def spawnProcess(executable: str, args: _coconut.typing.Iterable[str]) -> IO[ProcessHandle]:  #261 (line in Coconut source)
    """
    spawnProcess :: FilePath -> [String] -> IO ProcessHandle
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ProcessHandle(_popen(proc(executable, args))))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnProcess)  #261 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def spawnCommand(command: str) -> IO[ProcessHandle]:  #268 (line in Coconut source)
    """
    spawnCommand :: String -> IO ProcessHandle
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ProcessHandle(_popen(shell(command))))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnCommand)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def _exit_code(code: int) -> ExitCode:  #275 (line in Coconut source)
    if code == 0:  #276 (line in Coconut source)
        return _coconut_tail_call_of(ExitSuccess)()  #276 (line in Coconut source)
    return _coconut_tail_call_of(ExitFailure)(code)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exit_code)  #275 (line in Coconut source)


def _exit_signal(popen: _subprocess.Popen) -> _coconut.typing.Optional[int]:  #279 (line in Coconut source)
    """A file descriptor that's readable once the process has exited, where there's such a thing."""  #280 (line in Coconut source)
    # (Python only has it if the system that it was built on did)
    try:  #282 (line in Coconut source)
        return getattr(_os, "pidfd_open", const(None))(popen.pid)  #283 (line in Coconut source)
    except OSError:  #284 (line in Coconut source)
        return None  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exit_signal)  #279 (line in Coconut source)


def _pause(popen: _subprocess.Popen, fd: _coconut.typing.Optional[int]) -> None:  #288 (line in Coconut source)
    """Waits for the process, for a little while."""  #289 (line in Coconut source)
    if fd is None:  #290 (line in Coconut source)
        try:  #291 (line in Coconut source)
            popen.wait(0.05)  #292 (line in Coconut source)
        except _subprocess.TimeoutExpired:  #293 (line in Coconut source)
            pass  #294 (line in Coconut source)
    else:  #295 (line in Coconut source)
        poller = _select.poll()  #296 (line in Coconut source)
        poller.register(fd, _select.POLLIN)  #297 (line in Coconut source)
        poller.poll(50)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pause)  #288 (line in Coconut source)


def _wait(popen: _subprocess.Popen) -> int:  #301 (line in Coconut source)
    """
    Waits for a process, as popen.wait does, except that an asynchronous
    exception (like cancel's, or timeout's) can interrupt it, as in Haskell;
    it couldn't arrive during one long call.
    """  #306 (line in Coconut source)
    fd = _exit_signal(popen)  #307 (line in Coconut source)
    try:  #308 (line in Coconut source)
        while popen.poll() is None:  #309 (line in Coconut source)
            _interruptible_point()  #310 (line in Coconut source)
            _pause(popen, fd)  #311 (line in Coconut source)
    finally:  #312 (line in Coconut source)
        if fd is not None:  #313 (line in Coconut source)
            _os.close(fd)  #314 (line in Coconut source)
    return popen.returncode  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #301 (line in Coconut source)


def _run_to_end(cp: CreateProcess) -> ExitCode:  #318 (line in Coconut source)
    """Runs a command, which doesn't go on if waiting for it is interrupted."""  #319 (line in Coconut source)
    popen = _popen(cp)  #320 (line in Coconut source)
    try:  #321 (line in Coconut source)
        return _exit_code(_wait(popen))  #322 (line in Coconut source)
    except BaseException:  #323 (line in Coconut source)
        popen.terminate()  #324 (line in Coconut source)
        popen.wait()  #325 (line in Coconut source)
        raise  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_to_end)  #318 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def waitForProcess(ph: ProcessHandle) -> IO[ExitCode]:  #329 (line in Coconut source)
    """
    waitForProcess :: ProcessHandle -> IO ExitCode
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _exit_code(_wait(ph.popen)))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitForProcess)  #329 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def getProcessExitCode(ph: ProcessHandle) -> IO[Maybe[ExitCode]]:  #336 (line in Coconut source)
    """
    getProcessExitCode :: ProcessHandle -> IO (Maybe ExitCode)
    -- Nothing while the process is still running
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #341 (line in Coconut source)
            lambda: ((lambda code: nothing if code is None else Just(_exit_code(code))))(  #343 (line in Coconut source)
        ph.popen.poll()))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getProcessExitCode)  #336 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def terminateProcess(ph: ProcessHandle) -> IO[Unit]:  #348 (line in Coconut source)
    """
    terminateProcess :: ProcessHandle -> IO ()
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: ph.popen.terminate()))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(terminateProcess)  #348 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def getPid(ph: ProcessHandle) -> IO[Maybe[int]]:  #355 (line in Coconut source)
    """
    getPid :: ProcessHandle -> IO (Maybe Pid)
    -- Nothing once the process has finished
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: nothing if ph.popen.poll() is not None else Just(ph.popen.pid))  #360 (line in Coconut source)


#: getCurrentPid :: IO Pid
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPid)  #355 (line in Coconut source)


getCurrentPid: IO[int] = IO(_os.getpid)  #364 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #364 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def _interrupt_group(popen: _subprocess.Popen) -> None:  #367 (line in Coconut source)
    if _os.name == "nt":  #368 (line in Coconut source)
        return _coconut_tail_call_of(popen.send_signal)(getattr(_signal, "CTRL_BREAK_EVENT"))  #368 (line in Coconut source)
    return _coconut_tail_call_of(_os.killpg)(  #368 (line in Coconut source)
        _os.getpgid(popen.pid), _signal.SIGINT)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interrupt_group)  #367 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def interruptProcessGroupOf(ph: ProcessHandle) -> IO[Unit]:  #373 (line in Coconut source)
    """
    interruptProcessGroupOf :: ProcessHandle -> IO ()
    -- interrupts (with SIGINT) every process in the process's group, which is
    --  this process's group too unless it was started with create_group
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := _interrupt_group(ph.popen)) is None else __coconut_none_coalesce_0__))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interruptProcessGroupOf)  #373 (line in Coconut source)


def _quote(arg: str) -> str:  #382 (line in Coconut source)
    return (  #383 (line in Coconut source)
        arg  #384 (line in Coconut source)
        if arg and all((c.isalnum() or c in "-_.,/" for c in arg))  #385 (line in Coconut source)
        else "'" + arg.replace("'", "'\\''") + "'")  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quote)  #382 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def showCommandForUser(executable: str, args: _coconut.typing.Iterable[str]) -> str:  #390 (line in Coconut source)
    """
    showCommandForUser :: FilePath -> [String] -> String
    -- the command as it could be typed into a shell
    """  #394 (line in Coconut source)
    if _os.name == "nt":  #397 (line in Coconut source)
        return _coconut_tail_call_of(_subprocess.list2cmdline)([executable, *args])  #396 (line in Coconut source)
    return " ".join(map(_quote, [executable, *args]))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCommandForUser)  #390 (line in Coconut source)


def _describe(cp: CreateProcess) -> str:  #402 (line in Coconut source)
    _coconut_case_match_to_0 = cp.cmdspec  #402 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #403 (line in Coconut source)
    if TYPE_CHECKING:  #403 (line in Coconut source)
        _coconut_match_set_name_command = _coconut_sentinel  #403 (line in Coconut source)
        command = _coconut_sentinel  #403 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, ShellCommand):  #403 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ShellCommand and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ShellCommand, 'ShellCommand', 1)  #403 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #403 (line in Coconut source)
            _coconut_match_set_name_command = _coconut_match_temp_13[0]  #403 (line in Coconut source)
            _coconut_case_match_check_0 = True  #403 (line in Coconut source)
    if _coconut_case_match_check_0:  #403 (line in Coconut source)
        command = _coconut_match_set_name_command  #403 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #403 (line in Coconut source)
        return command  #403 (line in Coconut source)
    if TYPE_CHECKING:  # type: ignore  #404 (line in Coconut source)
        try: assert not _coconut.isinstance(cp.cmdspec, ShellCommand)  # type: ignore  #404 (line in Coconut source)
        finally: pass  # type: ignore  #404 (line in Coconut source)
    return " ".join((cp.cmdspec.executable,) + cp.cmdspec.args)  # type: ignore  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_describe)  #402 (line in Coconut source)


def _run(cp: CreateProcess, stdin: str) -> (_coconut.typing.Tuple[ExitCode, str, str]):  #407 (line in Coconut source)
    _coconut_where_p_2 = _popen(  #409 (line in Coconut source)
        cp, stdin=_subprocess.PIPE, stdout=_subprocess.PIPE, stderr=_subprocess.PIPE)  #410 (line in Coconut source)
    _coconut_where_out_0, _coconut_where_err_0 = _coconut_where_p_2.communicate(stdin)  #412 (line in Coconut source)


    return (_exit_code(_coconut_where_p_2.returncode), _coconut_where_out_0 or "", _coconut_where_err_0 or "")  #408 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #407 (line in Coconut source)


def _check(name: str, cp: CreateProcess, code: ExitCode) -> (_coconut.typing.Tuple[()]):  #415 (line in Coconut source)
    _coconut_match_to_0 = code  #416 (line in Coconut source)
    _coconut_match_check_2 = False  #416 (line in Coconut source)
    if TYPE_CHECKING:  #416 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #416 (line in Coconut source)
        n = _coconut_sentinel  #416 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, ExitFailure):  #416 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_to_0, ExitFailure, 'ExitFailure', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #416 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_14[0]  #416 (line in Coconut source)
            _coconut_match_check_2 = True  #416 (line in Coconut source)
    if _coconut_match_check_2:  #416 (line in Coconut source)
        n = _coconut_match_set_name_n  #416 (line in Coconut source)
    if _coconut_match_check_2:  #416 (line in Coconut source)
        raise OSError(f"{name}: {_describe(cp)} (exit {n}): failed")  #417 (line in Coconut source)
    elif TYPE_CHECKING:  #417 (line in Coconut source)
        try: assert not _coconut.isinstance(code, _coconut.unhandled_data_type(ExitFailure, 1)[0] or ExitFailure)  #417 (line in Coconut source)
        finally: pass  #417 (line in Coconut source)
    return ()  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #415 (line in Coconut source)


def _read(cp: CreateProcess, stdin: str) -> str:  #421 (line in Coconut source)
    _coconut_where_p_3 = _popen(cp, stdin=_subprocess.PIPE, stdout=_subprocess.PIPE)  #426 (line in Coconut source)
    _coconut_where_out_1 = _coconut_where_p_3.communicate(stdin)[0]  #427 (line in Coconut source)


    return ident(  #422 (line in Coconut source)
        _coconut_where_out_1 or "",  #423 (line in Coconut source)
        side_effect=lambda _: _check("readCreateProcess", cp, _exit_code(_coconut_where_p_3.returncode)))  #424 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #421 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def readCreateProcessWithExitCode(  #430 (line in Coconut source)
    cp: CreateProcess,  #431 (line in Coconut source)
    stdin: str  #432 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #433 (line in Coconut source)
    """
    readCreateProcessWithExitCode :: CreateProcess -> String -> IO (ExitCode, String, String)
    -- runs the process with stdin as its input, returning its exit code,
    --  output, and error output
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run(cp, stdin))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readCreateProcessWithExitCode)  #430 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def readProcessWithExitCode(  #442 (line in Coconut source)
    executable: str,  #443 (line in Coconut source)
    args: _coconut.typing.Iterable[str],  #444 (line in Coconut source)
    stdin: str  #445 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #446 (line in Coconut source)
    """
    readProcessWithExitCode :: FilePath -> [String] -> String -> IO (ExitCode, String, String)
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(readCreateProcessWithExitCode)(proc(executable, args), stdin)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessWithExitCode)  #442 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def readCreateProcess(cp: CreateProcess, stdin: str) -> IO[str]:  #453 (line in Coconut source)
    """
    readCreateProcess :: CreateProcess -> String -> IO String
    -- runs the process with stdin as its input, returning its output (its
    --  error output goes wherever std_err says); raises an IOError if it
    --  exits with a failure code
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read(cp, stdin))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readCreateProcess)  #453 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def readProcess(executable: str, args: _coconut.typing.Iterable[str], stdin: str) -> IO[str]:  #463 (line in Coconut source)
    """
    readProcess :: FilePath -> [String] -> String -> IO String
    -- e.g. unIO(readProcess("tr", ["a-z", "A-Z"], "hi")) == "HI"
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(readCreateProcess)(proc(executable, args), stdin)  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcess)  #463 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def _call(name: str, cp: CreateProcess) -> (_coconut.typing.Tuple[()]):  #471 (line in Coconut source)
    return _coconut_tail_call_of(_check)(name, cp, _run_to_end(cp))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #471 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def callCreateProcess(cp: CreateProcess) -> IO[Unit]:  #475 (line in Coconut source)
    """
    callCreateProcess :: CreateProcess -> IO ()
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _call("callCreateProcess", cp))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callCreateProcess)  #475 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def callProcess(executable: str, args: _coconut.typing.Iterable[str]) -> IO[Unit]:  #482 (line in Coconut source)
    """
    callProcess :: FilePath -> [String] -> IO ()
    -- runs a command and waits for it; raises an IOError if it fails
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _call("callProcess", proc(executable, args)))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callProcess)  #482 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def callCommand(command: str) -> IO[Unit]:  #490 (line in Coconut source)
    """
    callCommand :: String -> IO ()
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _call("callCommand", shell(command)))  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callCommand)  #490 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def system(command: str) -> IO[ExitCode]:  #497 (line in Coconut source)
    """
    system :: String -> IO ExitCode
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_to_end(shell(command)))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(system)  #497 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def rawSystem(executable: str, args: _coconut.typing.Iterable[str]) -> IO[ExitCode]:  #504 (line in Coconut source)
    """
    rawSystem :: String -> [String] -> IO ExitCode
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_to_end(proc(executable, args)))  #508 (line in Coconut source)


#: runCommand :: String -> IO ProcessHandle
if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawSystem)  #504 (line in Coconut source)


runCommand = spawnCommand  #512 (line in Coconut source)

#: type Pid = CPid
Pid = int  #515 (line in Coconut source)

cmdspec = ((lambda _coconut_obj: _coconut_obj.cmdspec) if TYPE_CHECKING else _coconut.operator.attrgetter("cmdspec"))  #517 (line in Coconut source)
cwd = ((lambda _coconut_obj: _coconut_obj.cwd) if TYPE_CHECKING else _coconut.operator.attrgetter("cwd"))  #518 (line in Coconut source)
env = ((lambda _coconut_obj: _coconut_obj.env) if TYPE_CHECKING else _coconut.operator.attrgetter("env"))  #519 (line in Coconut source)
std_in = ((lambda _coconut_obj: _coconut_obj.std_in) if TYPE_CHECKING else _coconut.operator.attrgetter("std_in"))  #520 (line in Coconut source)
std_out = ((lambda _coconut_obj: _coconut_obj.std_out) if TYPE_CHECKING else _coconut.operator.attrgetter("std_out"))  #521 (line in Coconut source)
std_err = ((lambda _coconut_obj: _coconut_obj.std_err) if TYPE_CHECKING else _coconut.operator.attrgetter("std_err"))  #522 (line in Coconut source)


__all__ = [  #525 (line in Coconut source)
    "CmdSpec",  #526 (line in Coconut source)
    "ShellCommand",  #527 (line in Coconut source)
    "RawCommand",  #528 (line in Coconut source)
    "StdStream",  #529 (line in Coconut source)
    "Inherit",  #530 (line in Coconut source)
    "UseHandle",  #531 (line in Coconut source)
    "CreatePipe",  #532 (line in Coconut source)
    "NoStream",  #533 (line in Coconut source)
    "CreateProcess",  #534 (line in Coconut source)
    "proc",  #535 (line in Coconut source)
    "shell",  #536 (line in Coconut source)
    "ProcessHandle",  #537 (line in Coconut source)
    "createProcess",  #538 (line in Coconut source)
    "cleanupProcess",  #539 (line in Coconut source)
    "withCreateProcess",  #540 (line in Coconut source)
    "spawnProcess",  #541 (line in Coconut source)
    "spawnCommand",  #542 (line in Coconut source)
    "waitForProcess",  #543 (line in Coconut source)
    "getProcessExitCode",  #544 (line in Coconut source)
    "terminateProcess",  #545 (line in Coconut source)
    "getPid",  #546 (line in Coconut source)
    "readCreateProcessWithExitCode",  #547 (line in Coconut source)
    "readProcessWithExitCode",  #548 (line in Coconut source)
    "readCreateProcess",  #549 (line in Coconut source)
    "readProcess",  #550 (line in Coconut source)
    "callProcess",  #551 (line in Coconut source)
    "callCommand",  #552 (line in Coconut source)
    "system",  #553 (line in Coconut source)
    "rawSystem",  #554 (line in Coconut source)
    "cmdspec",  #555 (line in Coconut source)
    "cwd",  #556 (line in Coconut source)
    "env",  #557 (line in Coconut source)
    "std_in",  #558 (line in Coconut source)
    "std_out",  #559 (line in Coconut source)
    "std_err",  #560 (line in Coconut source)
    "createProcess_",  #561 (line in Coconut source)
    "callCreateProcess",  #562 (line in Coconut source)
    "showCommandForUser",  #563 (line in Coconut source)
    "Pid",  #564 (line in Coconut source)
    "getCurrentPid",  #565 (line in Coconut source)
    "interruptProcessGroupOf",  #566 (line in Coconut source)
    "createPipe",  #567 (line in Coconut source)
    "createPipeFd",  #568 (line in Coconut source)
    "runProcess",  #569 (line in Coconut source)
    "runCommand",  #570 (line in Coconut source)
    "runInteractiveProcess",  #571 (line in Coconut source)
    "runInteractiveCommand"]  #572 (line in Coconut source)
