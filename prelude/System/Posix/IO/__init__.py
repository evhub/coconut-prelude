#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6454dbe

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/Posix/IO/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Posix.IO: files as the system has them, by number. Most programs are
better off with System.IO's handles, which these can be made into and from.
    from prelude.System.Posix.IO import closeFd, createPipe, fdRead, fdWrite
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



import os as _os  #7 (line in Coconut source)
import struct as _struct  #8 (line in Coconut source)
import sys as _sys  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import _file  #13 (line in Coconut source)
from prelude.base.io import _StdHandle  #13 (line in Coconut source)
from prelude.base.ioerror import _eof_error  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.System.IO import AbsoluteSeek  #16 (line in Coconut source)
from prelude.System.IO import RelativeSeek  #16 (line in Coconut source)
from prelude.System.IO import SeekFromEnd  #16 (line in Coconut source)
from prelude.System.IO import SeekMode  #16 (line in Coconut source)
from prelude.System.Posix.Internal import fcntl  #17 (line in Coconut source)
from prelude.System.Posix.Internal import maybe_fd  #17 (line in Coconut source)
from prelude.System.Posix.Internal import system_call  #17 (line in Coconut source)
from prelude.System.Posix.Internal import system_call_  #17 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    _Path = _coconut.TypeAliasType("_Path", '_coconut.typing.Union[str, bytes]')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _Path = _coconut_type_alias('_Path', '_coconut.typing.Union[str, bytes]', _coconut.globals())  #19 (line in Coconut source)


#: stdInput, stdOutput, stdError :: Fd
stdInput: int = 0  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)
stdOutput: int = 1  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)
stdError: int = 2  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)


# Opening:


@deriving(Ord, Read)  #30 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('OpenMode'))  #31 (line in Coconut source)
class _coconut_union_OpenMode(_coconut.union_base):  #31 (line in Coconut source)
    """
    data OpenMode = ReadOnly | WriteOnly | ReadWrite
    """  #34 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ReadOnly], _coconut.typing.Type[WriteOnly], _coconut.typing.Type[ReadWrite]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OpenMode]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('ReadOnly', 'WriteOnly', 'ReadWrite')  #31 (line in Coconut source)
class ReadOnly(_coconut_union_OpenMode, _coconut.collections.namedtuple("ReadOnly", ()), _coconut.union_variant):  #35 (line in Coconut source)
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

class WriteOnly(_coconut_union_OpenMode, _coconut.collections.namedtuple("WriteOnly", ()), _coconut.union_variant):  #36 (line in Coconut source)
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

class ReadWrite(_coconut_union_OpenMode, _coconut.collections.namedtuple("ReadWrite", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)



if TYPE_CHECKING:  #31 (line in Coconut source)
    OpenMode: _coconut.typing.TypeAlias = ReadOnly | WriteOnly | ReadWrite  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_OpenMode.__union_variants__ = (ReadOnly, WriteOnly, ReadWrite)  #31 (line in Coconut source)
    _coconut_union_OpenMode.__union__ = _coconut_union_OpenMode  #31 (line in Coconut source)
    OpenMode = _coconut_union_OpenMode  #31 (line in Coconut source)

@deriving(Ord, Read)  #40 (line in Coconut source)
class OpenFileFlags(_coconut.NamedTuple("OpenFileFlags", [("append", 'bool'), ("exclusive", 'bool'), ("noctty", 'bool'), ("nonBlock", 'bool'), ("trunc", 'bool'), ("nofollow", 'bool'), ("creat", 'Maybe[int]'), ("cloexec", 'bool'), ("directory", 'bool'), ("sync", 'bool')])):  #41 (line in Coconut source)
    """
    data OpenFileFlags = OpenFileFlags { append, exclusive, noctty, nonBlock, trunc,
        nofollow :: Bool, creat :: Maybe FileMode, cloexec, directory, sync :: Bool }
    -- creat is the mode of the file to make if there's none
    """  #57 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('append', 'exclusive', 'noctty', 'nonBlock', 'trunc', 'nofollow', 'creat', 'cloexec', 'directory', 'sync')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        append: bool  #41 (line in Coconut source)
        exclusive: bool  #41 (line in Coconut source)
        noctty: bool  #41 (line in Coconut source)
        nonBlock: bool  #41 (line in Coconut source)
        trunc: bool  #41 (line in Coconut source)
        nofollow: bool  #41 (line in Coconut source)
        creat: Maybe[int]  #41 (line in Coconut source)
        cloexec: bool  #41 (line in Coconut source)
        directory: bool  #41 (line in Coconut source)
        sync: bool  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (append, exclusive, noctty, nonBlock, trunc, nofollow, creat, cloexec, directory, sync,) = _coconut.data_field_getters(10)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    def __new__(cls,  #41 (line in Coconut source)
        append: bool=False,  #42 (line in Coconut source)
        exclusive: bool=False,  #43 (line in Coconut source)
        noctty: bool=False,  #44 (line in Coconut source)
        nonBlock: bool=False,  #45 (line in Coconut source)
        trunc: bool=False,  #46 (line in Coconut source)
        nofollow: bool=False,  #47 (line in Coconut source)
        creat: Maybe[int]=nothing,  #48 (line in Coconut source)
        cloexec: bool=False,  #49 (line in Coconut source)
        directory: bool=False,  #50 (line in Coconut source)
        sync: bool=False):  #51 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (append, exclusive, noctty, nonBlock, trunc, nofollow, creat, cloexec, directory, sync))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9]}  #41 (line in Coconut source)
        _field_defaults = {"append": __new__.__defaults__[0], "exclusive": __new__.__defaults__[1], "noctty": __new__.__defaults__[2], "nonBlock": __new__.__defaults__[3], "trunc": __new__.__defaults__[4], "nofollow": __new__.__defaults__[5], "creat": __new__.__defaults__[6], "cloexec": __new__.__defaults__[7], "directory": __new__.__defaults__[8], "sync": __new__.__defaults__[9]}  #41 (line in Coconut source)
    __record_syntax__ = True  #58 (line in Coconut source)


    #: defaultFileFlags :: OpenFileFlags
    #: -- none of them: defaultFileFlags._replace(trunc=True) truncates a file
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('append', 'exclusive', 'noctty', 'nonBlock', 'trunc', 'nofollow', 'creat', 'cloexec', 'directory', 'sync'))  #58 (line in Coconut source)

defaultFileFlags: OpenFileFlags = OpenFileFlags()  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    def _mode_flag(mode: OpenMode) -> int:  #66 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #66 (line in Coconut source)
            if _coconut.isinstance(mode, ReadOnly) or _coconut.isinstance(mode, WriteOnly) or _coconut.isinstance(mode, ReadWrite):  #66 (line in Coconut source)
                pass  #66 (line in Coconut source)
            else:  #66 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #66 (line in Coconut source)
        if _coconut.isinstance(mode, ReadOnly):  #68 (line in Coconut source)
            return _os.O_RDONLY  #68 (line in Coconut source)
        if _coconut.isinstance(mode, WriteOnly):  #69 (line in Coconut source)
            return _os.O_WRONLY  #69 (line in Coconut source)
        if _coconut.isinstance(mode, ReadWrite):  #70 (line in Coconut source)
            return _os.O_RDWR  #70 (line in Coconut source)


        raise _coconut.NotImplementedError  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'OpenMode', "return": 'int'})  #66 (line in Coconut source)
    def _mode_flag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ReadOnly):  #68 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, ReadOnly, 'ReadOnly', 0)  #68 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)

                return _os.O_RDONLY  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, WriteOnly):  #69 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, WriteOnly, 'WriteOnly', 0)  #69 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)

                return _os.O_WRONLY  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ReadWrite):  #70 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, ReadWrite, 'ReadWrite', 0)  #70 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)

                return _os.O_RDWR  #70 (line in Coconut source)



        if _coconut_match_check_0 is False:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mode_flag', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)




@_coconut_tco  #73 (line in Coconut source)
def _flag(name: str, wanted: bool) -> int:  #73 (line in Coconut source)
    if wanted:  #73 (line in Coconut source)
        return _coconut_tail_call_of(getattr)(_os, name)  #73 (line in Coconut source)
    return 0  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flag)  #73 (line in Coconut source)


def _open(  #76 (line in Coconut source)
    dirfd: Maybe[int],  #77 (line in Coconut source)
    path: _Path,  #78 (line in Coconut source)
    mode: OpenMode,  #79 (line in Coconut source)
    flags: OpenFileFlags  #80 (line in Coconut source)
    ) -> int:  #81 (line in Coconut source)
    _coconut_where_bits_0 = (  #84 (line in Coconut source)
        _mode_flag(mode)  #85 (line in Coconut source)
        | _flag("O_APPEND", flags.append)  #86 (line in Coconut source)
        | _flag("O_EXCL", flags.exclusive)  #87 (line in Coconut source)
        | _flag("O_NOCTTY", flags.noctty)  #88 (line in Coconut source)
        | _flag("O_NONBLOCK", flags.nonBlock)  #89 (line in Coconut source)
        | _flag("O_TRUNC", flags.trunc)  #90 (line in Coconut source)
        | _flag("O_NOFOLLOW", flags.nofollow)  #91 (line in Coconut source)
        | _flag("O_CREAT", (isinstance)(flags.creat, Just))  #92 (line in Coconut source)
        | _flag("O_DIRECTORY", flags.directory)  #93 (line in Coconut source)
        | _flag("O_SYNC", flags.sync))  #94 (line in Coconut source)
    _coconut_where_permissions_0 = flags.creat.x if (isinstance)(flags.creat, Just) else 0  #96 (line in Coconut source)
    _coconut_where_fd_0 = _os.open(path, _coconut_where_bits_0, _coconut_where_permissions_0, dir_fd=maybe_fd(dirfd))  #97 (line in Coconut source)


    return (ident(_coconut_where_fd_0, side_effect=_coconut_complex_partial(_os.set_inheritable, {1: not flags.cloexec}, 2, ())))  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #76 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def openFdAt(  #100 (line in Coconut source)
    dirfd: Maybe[int],  #101 (line in Coconut source)
    path: _Path,  #102 (line in Coconut source)
    mode: OpenMode,  #103 (line in Coconut source)
    flags: OpenFileFlags  #104 (line in Coconut source)
    ) -> IO[int]:  #105 (line in Coconut source)
    """
    openFdAt :: Maybe Fd -> FilePath -> OpenMode -> OpenFileFlags -> IO Fd
    -- a path that isn't absolute starts from the directory, if there's one
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("openFdAt", lambda: _open(dirfd, path, mode, flags))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openFdAt)  #100 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def openFd(path: _Path, mode: OpenMode, flags: OpenFileFlags) -> IO[int]:  #113 (line in Coconut source)
    """
    openFd :: FilePath -> OpenMode -> OpenFileFlags -> IO Fd
    -- programs that this one turns into have it too, unless cloexec is set
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("openFd", lambda: _open(nothing, path, mode, flags))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openFd)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def createFileAt(dirfd: Maybe[int], path: _Path, mode: int) -> IO[int]:  #121 (line in Coconut source)
    """
    createFileAt :: Maybe Fd -> FilePath -> FileMode -> IO Fd
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(openFdAt)(  #125 (line in Coconut source)
        dirfd, path, WriteOnly(), defaultFileFlags._replace(trunc=True, creat=Just(mode)))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createFileAt)  #121 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def createFile(path: _Path, mode: int) -> IO[int]:  #130 (line in Coconut source)
    """
    createFile :: FilePath -> FileMode -> IO Fd
    -- makes an empty file, or empties the one that's there, to write to
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(createFileAt)(nothing, path, mode)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createFile)  #130 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def closeFd(fd: int) -> IO[Unit]:  #138 (line in Coconut source)
    """
    closeFd :: Fd -> IO ()
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("closeFd", lambda: _os.close(fd))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeFd)  #138 (line in Coconut source)


def _inheritable(fd: int) -> int:  #145 (line in Coconut source)
    return ident(fd, side_effect=_coconut_complex_partial(_os.set_inheritable, {1: True}, 2, ()))  #145 (line in Coconut source)


#: createPipe :: IO (Fd, Fd)
#: -- what's written to the second can be read from the first
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inheritable)  #145 (line in Coconut source)


createPipe: IO[(_coconut.typing.Tuple[int, int])] = system_call(  #150 (line in Coconut source)
    "createPipe", lambda: T.cast(T.Any, tuple(map(_inheritable, _os.pipe()))))  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def dup(fd: int) -> IO[int]:  #155 (line in Coconut source)
    """
    dup :: Fd -> IO Fd
    -- another number for the same open file
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("dup", lambda: _inheritable(_os.dup(fd)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dup)  #155 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def dupTo(fd: int, new: int) -> IO[int]:  #163 (line in Coconut source)
    """
    dupTo :: Fd -> Fd -> IO Fd
    -- makes new the same as fd, closing what it was
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("dupTo", lambda: _os.dup2(fd, new))  #168 (line in Coconut source)


# Handles:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dupTo)  #163 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def _to_fd(handle: T.Any) -> int:  #174 (line in Coconut source)
    file = _file(handle, "handleToFd")  #175 (line in Coconut source)
    if (hasattr)(file, "flush"):  #176 (line in Coconut source)
        file.flush()  #177 (line in Coconut source)
    if (isinstance)(handle, _StdHandle):  #178 (line in Coconut source)
        return _coconut_tail_call_of(file.fileno)()  #179 (line in Coconut source)
    fd = _inheritable(_os.dup(file.fileno()))  #180 (line in Coconut source)
    file.close()  #181 (line in Coconut source)
    return fd  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_fd)  #174 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def handleToFd(handle: T.Any) -> IO[int]:  #185 (line in Coconut source)
    """
    handleToFd :: Handle -> IO Fd
    -- flushes and closes the handle, except for stdin, stdout, and stderr,
    --  which Python needs
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("handleToFd", lambda: _to_fd(handle))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleToFd)  #185 (line in Coconut source)


if TYPE_CHECKING:  #194 (line in Coconut source)
    def _handle_mode(flags: int) -> str:  #194 (line in Coconut source)
        """How Python opens a file whose flags (of F_GETFL) say how it can be used."""  #194 (line in Coconut source)

        if flags & 3 == _os.O_RDONLY:  #197 (line in Coconut source)
            return "r"  #197 (line in Coconut source)
        if flags & _os.O_APPEND:  #198 (line in Coconut source)
            return "a"  #198 (line in Coconut source)
        if flags & 3 == _os.O_WRONLY:  #199 (line in Coconut source)
            return "w"  #199 (line in Coconut source)
        return "r+"  #200 (line in Coconut source)


else:  #194 (line in Coconut source)
    @_coconut_match_params('0 flags', {"flags": 'int', "return": 'str'})  #194 (line in Coconut source)
    def _handle_mode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        """How Python opens a file whose flags (of F_GETFL) say how it can be used."""  #194 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #194 (line in Coconut source)
        if not _coconut_match_check_1:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #197 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_match_temp_6  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_1 = True  #197 (line in Coconut source)
            if _coconut_match_check_1:  #197 (line in Coconut source)
                flags = _coconut_match_set_name_flags  #197 (line in Coconut source)
                if flags & 3 == _os.O_RDONLY:  #197 (line in Coconut source)

                    return "r"  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    _coconut_match_check_1 = False  #197 (line in Coconut source)

        if not _coconut_match_check_1:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #198 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_match_temp_7  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_1 = True  #198 (line in Coconut source)
            if _coconut_match_check_1:  #198 (line in Coconut source)
                flags = _coconut_match_set_name_flags  #198 (line in Coconut source)
                if flags & _os.O_APPEND:  #198 (line in Coconut source)

                    return "a"  #198 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    _coconut_match_check_1 = False  #198 (line in Coconut source)

        if not _coconut_match_check_1:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("flags" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flags")  #199 (line in Coconut source)
                _coconut_match_set_name_flags = _coconut_match_temp_8  #199 (line in Coconut source)
                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                    _coconut_match_check_1 = True  #199 (line in Coconut source)
            if _coconut_match_check_1:  #199 (line in Coconut source)
                flags = _coconut_match_set_name_flags  #199 (line in Coconut source)
                if flags & 3 == _os.O_WRONLY:  #199 (line in Coconut source)

                    return "w"  #199 (line in Coconut source)
                else:  #199 (line in Coconut source)
                    _coconut_match_check_1 = False  #199 (line in Coconut source)

        if not _coconut_match_check_1:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_1 = True  #200 (line in Coconut source)
            if _coconut_match_check_1:  #200 (line in Coconut source)

                return "r+"  #200 (line in Coconut source)



        if _coconut_match_check_1 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handle_mode', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)




@_coconut_tco  #203 (line in Coconut source)
def _to_handle(fd: int) -> T.Any:  #203 (line in Coconut source)
    mode = _handle_mode(fcntl.fcntl(fd, fcntl.F_GETFL))  #204 (line in Coconut source)
    try:  #205 (line in Coconut source)
        return _os.fdopen(fd, mode)  #206 (line in Coconut source)
    except OSError:  # (it can't be both read and written as text if it can't seek)  #207 (line in Coconut source)
        return _coconut_tail_call_of(_os.fdopen)(fd, mode + "b", buffering=0)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_handle)  #203 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def fdToHandle(fd: int) -> IO[T.Any]:  #211 (line in Coconut source)
    """
    fdToHandle :: Fd -> IO Handle
    -- the handle closes it
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("fdToHandle", lambda: _to_handle(fd))  #216 (line in Coconut source)


# Reading and writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fdToHandle)  #211 (line in Coconut source)


def _read(fd: int, size: int) -> bytes:  #222 (line in Coconut source)
    """What can be read at once, which is nothing only if size is 0."""  #223 (line in Coconut source)
    if size == 0:  #224 (line in Coconut source)
        return b""  #225 (line in Coconut source)
    found = _os.read(fd, size)  #226 (line in Coconut source)
    if not found:  #227 (line in Coconut source)
        raise _eof_error("fdRead", None)  #228 (line in Coconut source)
    return found  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #222 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def fdRead(fd: int, size: int) -> IO[(_coconut.typing.Tuple[str, int])]:  #232 (line in Coconut source)
    """
    fdRead :: Fd -> ByteCount -> IO (String, ByteCount)
    -- some of what there is, up to size bytes, as text in UTF-8, and how many
    --  bytes it was; raises an IOError that isEOFError at the end. There's one
    --  for bytes in System.Posix.IO.ByteString
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(system_call("fdRead", lambda: _read(fd, size)).__fmap__)(  #239 (line in Coconut source)
        lambda found: (found.decode("utf-8", "surrogateescape"), len(found)))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fdRead)  #232 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def fdWrite(fd: int, text: str) -> IO[int]:  #244 (line in Coconut source)
    """
    fdWrite :: Fd -> String -> IO ByteCount
    -- writes some of the text, in UTF-8, and returns how many bytes it was
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("fdWrite", lambda: _os.write(fd, text.encode("utf-8", "surrogateescape")))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fdWrite)  #244 (line in Coconut source)


if TYPE_CHECKING:  #252 (line in Coconut source)
    def _whence(mode: SeekMode) -> int:  #252 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #252 (line in Coconut source)
            if _coconut.isinstance(mode, _coconut.unhandled_data_type(AbsoluteSeek, 0)[0] or AbsoluteSeek) or _coconut.isinstance(mode, _coconut.unhandled_data_type(RelativeSeek, 0)[0] or RelativeSeek) or _coconut.isinstance(mode, _coconut.unhandled_data_type(SeekFromEnd, 0)[0] or SeekFromEnd):  #252 (line in Coconut source)
                pass  #252 (line in Coconut source)
            else:  #252 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #252 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, AbsoluteSeek, 'AbsoluteSeek', 0)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, RelativeSeek, 'RelativeSeek', 0)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SeekFromEnd, 'SeekFromEnd', 0)  # type: _coconut_matched_fields  #256 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(AbsoluteSeek, _coconut.typing.cast(AbsoluteSeek, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #254 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_0):  #254 (line in Coconut source)
            return _os.SEEK_SET  #254 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(RelativeSeek, _coconut.typing.cast(RelativeSeek, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #255 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_1):  #255 (line in Coconut source)
            return _os.SEEK_CUR  #255 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SeekFromEnd, _coconut.typing.cast(SeekFromEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #256 (line in Coconut source)
        if _coconut.is_instance(mode, _coconut_case_instance_2):  #256 (line in Coconut source)
            return _os.SEEK_END  #256 (line in Coconut source)


        raise _coconut.NotImplementedError  #252 (line in Coconut source)
else:  #252 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'SeekMode', "return": 'int'})  #252 (line in Coconut source)
    def _whence(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
        if not _coconut_match_check_2:  #254 (line in Coconut source)
            if _coconut_match_args_len == 1:  #254 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, AbsoluteSeek if TYPE_CHECKING or _coconut_type(AbsoluteSeek) is _coconut_type else _coconut_checkable(AbsoluteSeek)):  #254 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, AbsoluteSeek, 'AbsoluteSeek', 0)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_2 = True  #254 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #254 (line in Coconut source)
                        _coconut_match_check_2 = None  #254 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, AbsoluteSeek, 'AbsoluteSeek', 0, ())  #254 (line in Coconut source)
            if _coconut_match_check_2:  #254 (line in Coconut source)

                return _os.SEEK_SET  #254 (line in Coconut source)

        if not _coconut_match_check_2:  #255 (line in Coconut source)
            if _coconut_match_args_len == 1:  #255 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, RelativeSeek if TYPE_CHECKING or _coconut_type(RelativeSeek) is _coconut_type else _coconut_checkable(RelativeSeek)):  #255 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, RelativeSeek, 'RelativeSeek', 0)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_2 = True  #255 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #255 (line in Coconut source)
                        _coconut_match_check_2 = None  #255 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, RelativeSeek, 'RelativeSeek', 0, ())  #255 (line in Coconut source)
            if _coconut_match_check_2:  #255 (line in Coconut source)

                return _os.SEEK_CUR  #255 (line in Coconut source)

        if not _coconut_match_check_2:  #256 (line in Coconut source)
            if _coconut_match_args_len == 1:  #256 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, SeekFromEnd if TYPE_CHECKING or _coconut_type(SeekFromEnd) is _coconut_type else _coconut_checkable(SeekFromEnd)):  #256 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, SeekFromEnd, 'SeekFromEnd', 0)  # type: _coconut_matched_fields  #256 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #256 (line in Coconut source)
                        if not _coconut_match_kwargs:  #256 (line in Coconut source)
                            _coconut_match_check_2 = True  #256 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #256 (line in Coconut source)
                        _coconut_match_check_2 = None  #256 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, SeekFromEnd, 'SeekFromEnd', 0, ())  #256 (line in Coconut source)
            if _coconut_match_check_2:  #256 (line in Coconut source)

                return _os.SEEK_END  #256 (line in Coconut source)



        if not _coconut_match_check_2:  #252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _whence', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #252 (line in Coconut source)




@_coconut_tco  #259 (line in Coconut source)
def fdSeek(fd: int, mode: SeekMode, offset: int) -> IO[int]:  #259 (line in Coconut source)
    """
    fdSeek :: Fd -> SeekMode -> FileOffset -> IO FileOffset
    -- returns the new position
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("fdSeek", lambda: _os.lseek(fd, offset, _whence(mode)))  #264 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fdSeek)  #259 (line in Coconut source)


@deriving(Ord, Read)  #270 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('FdOption'))  #271 (line in Coconut source)
class _coconut_union_FdOption(_coconut.union_base):  #271 (line in Coconut source)
    """
    data FdOption = AppendOnWrite | CloseOnExec | NonBlockingRead | SynchronousWrites
    """  #274 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    if TYPE_CHECKING:  #271 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AppendOnWrite], _coconut.typing.Type[CloseOnExec], _coconut.typing.Type[NonBlockingRead], _coconut.typing.Type[SynchronousWrites]], ...]]'  #271 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FdOption]]'  #271 (line in Coconut source)
    else:  #271 (line in Coconut source)
        _coconut_union_variants = ('AppendOnWrite', 'CloseOnExec', 'NonBlockingRead', 'SynchronousWrites')  #271 (line in Coconut source)
class AppendOnWrite(_coconut_union_FdOption, _coconut.collections.namedtuple("AppendOnWrite", ()), _coconut.union_variant):  #275 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ()  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #275 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #275 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #275 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #275 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #275 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #275 (line in Coconut source)

class CloseOnExec(_coconut_union_FdOption, _coconut.collections.namedtuple("CloseOnExec", ()), _coconut.union_variant):  #276 (line in Coconut source)
    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ()  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)

class NonBlockingRead(_coconut_union_FdOption, _coconut.collections.namedtuple("NonBlockingRead", ()), _coconut.union_variant):  #277 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ()  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)

class SynchronousWrites(_coconut_union_FdOption, _coconut.collections.namedtuple("SynchronousWrites", ()), _coconut.union_variant):  #278 (line in Coconut source)
    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ()  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)



if TYPE_CHECKING:  #271 (line in Coconut source)
    FdOption: _coconut.typing.TypeAlias = AppendOnWrite | CloseOnExec | NonBlockingRead | SynchronousWrites  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    _coconut_union_FdOption.__union_variants__ = (AppendOnWrite, CloseOnExec, NonBlockingRead, SynchronousWrites)  #271 (line in Coconut source)
    _coconut_union_FdOption.__union__ = _coconut_union_FdOption  #271 (line in Coconut source)
    FdOption = _coconut_union_FdOption  #271 (line in Coconut source)

if TYPE_CHECKING:  #281 (line in Coconut source)
    def _option(option: FdOption) -> (_coconut.typing.Tuple[int, int, int]):  #281 (line in Coconut source)
        """An option's commands to get and set the flags that it's one of, and its own."""  #281 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #281 (line in Coconut source)
            if _coconut.isinstance(option, CloseOnExec) or _coconut.isinstance(option, AppendOnWrite) or _coconut.isinstance(option, NonBlockingRead) or _coconut.isinstance(option, SynchronousWrites):  #281 (line in Coconut source)
                pass  #281 (line in Coconut source)
            else:  #281 (line in Coconut source)
                _coconut.match_must_be_total(option)  #281 (line in Coconut source)
        if _coconut.isinstance(option, CloseOnExec):  #284 (line in Coconut source)
            return (fcntl.F_GETFD, fcntl.F_SETFD, fcntl.FD_CLOEXEC)  #284 (line in Coconut source)
        if _coconut.isinstance(option, AppendOnWrite):  #285 (line in Coconut source)
            return (fcntl.F_GETFL, fcntl.F_SETFL, _os.O_APPEND)  #285 (line in Coconut source)
        if _coconut.isinstance(option, NonBlockingRead):  #286 (line in Coconut source)
            return (fcntl.F_GETFL, fcntl.F_SETFL, _os.O_NONBLOCK)  #286 (line in Coconut source)
        if _coconut.isinstance(option, SynchronousWrites):  #287 (line in Coconut source)
            return (fcntl.F_GETFL, fcntl.F_SETFL, _os.O_SYNC)  #287 (line in Coconut source)


        raise _coconut.NotImplementedError  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    @_coconut_match_params('1 option', {"option": 'FdOption', "return": '(_coconut.typing.Tuple[int, int, int])'})  #281 (line in Coconut source)
    def _option(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """An option's commands to get and set the flags that it's one of, and its own."""  #281 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        if not _coconut_match_check_3:  #284 (line in Coconut source)
            if _coconut_match_args_len == 1:  #284 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #284 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, CloseOnExec):  #284 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_15, CloseOnExec, 'CloseOnExec', 0)  #284 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_3 = True  #284 (line in Coconut source)
            if _coconut_match_check_3:  #284 (line in Coconut source)

                return (fcntl.F_GETFD, fcntl.F_SETFD, fcntl.FD_CLOEXEC)  #284 (line in Coconut source)

        if not _coconut_match_check_3:  #285 (line in Coconut source)
            if _coconut_match_args_len == 1:  #285 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #285 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, AppendOnWrite):  #285 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, AppendOnWrite, 'AppendOnWrite', 0)  #285 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_3 = True  #285 (line in Coconut source)
            if _coconut_match_check_3:  #285 (line in Coconut source)

                return (fcntl.F_GETFL, fcntl.F_SETFL, _os.O_APPEND)  #285 (line in Coconut source)

        if not _coconut_match_check_3:  #286 (line in Coconut source)
            if _coconut_match_args_len == 1:  #286 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, NonBlockingRead):  #286 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, NonBlockingRead, 'NonBlockingRead', 0)  #286 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_3 = True  #286 (line in Coconut source)
            if _coconut_match_check_3:  #286 (line in Coconut source)

                return (fcntl.F_GETFL, fcntl.F_SETFL, _os.O_NONBLOCK)  #286 (line in Coconut source)

        if not _coconut_match_check_3:  #287 (line in Coconut source)
            if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, SynchronousWrites):  #287 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, SynchronousWrites, 'SynchronousWrites', 0)  #287 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_3 = True  #287 (line in Coconut source)
            if _coconut_match_check_3:  #287 (line in Coconut source)

                return (fcntl.F_GETFL, fcntl.F_SETFL, _os.O_SYNC)  #287 (line in Coconut source)



        if _coconut_match_check_3 is False:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _option', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)




def _query(fd: int, option: FdOption) -> bool:  #290 (line in Coconut source)
    _coconut_where_getting_0, _coconut_where___0, _coconut_where_flag_0 = _option(option)  #293 (line in Coconut source)


    return (fcntl.fcntl(fd, _coconut_where_getting_0) & _coconut_where_flag_0 == _coconut_where_flag_0)  #291 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #290 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def _set_option(fd: int, option: FdOption, on: bool) -> None:  #296 (line in Coconut source)
    _coconut_where_getting_1, _coconut_where_setting_0, _coconut_where_flag_1 = _option(option)  #299 (line in Coconut source)
    _coconut_where_before_0 = fcntl.fcntl(fd, _coconut_where_getting_1)  #300 (line in Coconut source)


    return _coconut_tail_call_of(fcntl.fcntl)(fd, _coconut_where_setting_0, _coconut_where_before_0 | _coconut_where_flag_1 if on else _coconut_where_before_0 & ~_coconut_where_flag_1)  #297 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_option)  #296 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def queryFdOption(fd: int, option: FdOption) -> IO[bool]:  #303 (line in Coconut source)
    """
    queryFdOption :: Fd -> FdOption -> IO Bool
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("queryFdOption", lambda: _query(fd, option))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryFdOption)  #303 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def setFdOption(fd: int, option: FdOption, on: bool) -> IO[Unit]:  #310 (line in Coconut source)
    """
    setFdOption :: Fd -> FdOption -> Bool -> IO ()
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setFdOption", lambda: _set_option(fd, option, on))  #314 (line in Coconut source)


# Locks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFdOption)  #310 (line in Coconut source)


@deriving(Ord, Read)  #320 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('LockRequest'))  #321 (line in Coconut source)
class _coconut_union_LockRequest(_coconut.union_base):  #321 (line in Coconut source)
    """
    data LockRequest = ReadLock | WriteLock | Unlock
    """  #324 (line in Coconut source)
    __slots__ = ()  #321 (line in Coconut source)
    if TYPE_CHECKING:  #321 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ReadLock], _coconut.typing.Type[WriteLock], _coconut.typing.Type[Unlock]], ...]]'  #321 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LockRequest]]'  #321 (line in Coconut source)
    else:  #321 (line in Coconut source)
        _coconut_union_variants = ('ReadLock', 'WriteLock', 'Unlock')  #321 (line in Coconut source)
class ReadLock(_coconut_union_LockRequest, _coconut.collections.namedtuple("ReadLock", ()), _coconut.union_variant):  #325 (line in Coconut source)
    __slots__ = ()  #325 (line in Coconut source)
    _coconut_is_data = True  #325 (line in Coconut source)
    __match_args__ = ()  #325 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #325 (line in Coconut source)
    def __eq__(self, other):  #325 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #325 (line in Coconut source)
    def __hash__(self):  #325 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #325 (line in Coconut source)
    if not TYPE_CHECKING:  #325 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #325 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #325 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #325 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #325 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #325 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #325 (line in Coconut source)

class WriteLock(_coconut_union_LockRequest, _coconut.collections.namedtuple("WriteLock", ()), _coconut.union_variant):  #326 (line in Coconut source)
    __slots__ = ()  #326 (line in Coconut source)
    _coconut_is_data = True  #326 (line in Coconut source)
    __match_args__ = ()  #326 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #326 (line in Coconut source)
    def __eq__(self, other):  #326 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #326 (line in Coconut source)
    def __hash__(self):  #326 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #326 (line in Coconut source)
    if not TYPE_CHECKING:  #326 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #326 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #326 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #326 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #326 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #326 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #326 (line in Coconut source)

class Unlock(_coconut_union_LockRequest, _coconut.collections.namedtuple("Unlock", ()), _coconut.union_variant):  #327 (line in Coconut source)
    __slots__ = ()  #327 (line in Coconut source)
    _coconut_is_data = True  #327 (line in Coconut source)
    __match_args__ = ()  #327 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #327 (line in Coconut source)
    def __eq__(self, other):  #327 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #327 (line in Coconut source)
    def __hash__(self):  #327 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #327 (line in Coconut source)
    if not TYPE_CHECKING:  #327 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #327 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #327 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #327 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #327 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #327 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #327 (line in Coconut source)



#: type FileLock = (LockRequest, SeekMode, FileOffset, FileOffset)
#: -- where a lock starts, and how long it is, where 0 is up to the end
if TYPE_CHECKING:  #321 (line in Coconut source)
    LockRequest: _coconut.typing.TypeAlias = ReadLock | WriteLock | Unlock  #321 (line in Coconut source)
else:  #321 (line in Coconut source)
    _coconut_union_LockRequest.__union_variants__ = (ReadLock, WriteLock, Unlock)  #321 (line in Coconut source)
    _coconut_union_LockRequest.__union__ = _coconut_union_LockRequest  #321 (line in Coconut source)
    LockRequest = _coconut_union_LockRequest  #321 (line in Coconut source)

if TYPE_CHECKING:  #332 (line in Coconut source)
    FileLock = _coconut.TypeAliasType("FileLock", '(_coconut.typing.Tuple[LockRequest, SeekMode, int, int])')  # type: _coconut.typing.TypeAlias  #332 (line in Coconut source)
else:  #332 (line in Coconut source)
    FileLock = _coconut_type_alias('FileLock', '(_coconut.typing.Tuple[LockRequest, SeekMode, int, int])', _coconut.globals())  #332 (line in Coconut source)



if TYPE_CHECKING:  #335 (line in Coconut source)
    def _lock_type(request: LockRequest) -> int:  #335 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #335 (line in Coconut source)
            if _coconut.isinstance(request, ReadLock) or _coconut.isinstance(request, WriteLock) or _coconut.isinstance(request, Unlock):  #335 (line in Coconut source)
                pass  #335 (line in Coconut source)
            else:  #335 (line in Coconut source)
                _coconut.match_must_be_total(request)  #335 (line in Coconut source)
        if _coconut.isinstance(request, ReadLock):  #337 (line in Coconut source)
            return fcntl.F_RDLCK  #337 (line in Coconut source)
        if _coconut.isinstance(request, WriteLock):  #338 (line in Coconut source)
            return fcntl.F_WRLCK  #338 (line in Coconut source)
        if _coconut.isinstance(request, Unlock):  #339 (line in Coconut source)
            return fcntl.F_UNLCK  #339 (line in Coconut source)


        raise _coconut.NotImplementedError  #335 (line in Coconut source)
else:  #335 (line in Coconut source)
    @_coconut_match_params('1 request', {"request": 'LockRequest', "return": 'int'})  #335 (line in Coconut source)
    def _lock_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #335 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #335 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #335 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #335 (line in Coconut source)
        if not _coconut_match_check_4:  #337 (line in Coconut source)
            if _coconut_match_args_len == 1:  #337 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #337 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, ReadLock):  #337 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_23, ReadLock, 'ReadLock', 0)  #337 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #337 (line in Coconut source)
                        if not _coconut_match_kwargs:  #337 (line in Coconut source)
                            _coconut_match_check_4 = True  #337 (line in Coconut source)
            if _coconut_match_check_4:  #337 (line in Coconut source)

                return fcntl.F_RDLCK  #337 (line in Coconut source)

        if not _coconut_match_check_4:  #338 (line in Coconut source)
            if _coconut_match_args_len == 1:  #338 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #338 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, WriteLock):  #338 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_25, WriteLock, 'WriteLock', 0)  #338 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #338 (line in Coconut source)
                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                            _coconut_match_check_4 = True  #338 (line in Coconut source)
            if _coconut_match_check_4:  #338 (line in Coconut source)

                return fcntl.F_WRLCK  #338 (line in Coconut source)

        if not _coconut_match_check_4:  #339 (line in Coconut source)
            if _coconut_match_args_len == 1:  #339 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Unlock):  #339 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, Unlock, 'Unlock', 0)  #339 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  #339 (line in Coconut source)
                            _coconut_match_check_4 = True  #339 (line in Coconut source)
            if _coconut_match_check_4:  #339 (line in Coconut source)

                return fcntl.F_UNLCK  #339 (line in Coconut source)



        if _coconut_match_check_4 is False:  #335 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lock_type', _coconut_match_args, _coconut_match_kwargs)  #335 (line in Coconut source)




if TYPE_CHECKING:  #342 (line in Coconut source)
    def _lock_operation(request: LockRequest) -> int:  #342 (line in Coconut source)
        """What lockf calls a lock."""  #342 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #342 (line in Coconut source)
            if _coconut.isinstance(request, ReadLock) or _coconut.isinstance(request, WriteLock) or _coconut.isinstance(request, Unlock):  #342 (line in Coconut source)
                pass  #342 (line in Coconut source)
            else:  #342 (line in Coconut source)
                _coconut.match_must_be_total(request)  #342 (line in Coconut source)
        if _coconut.isinstance(request, ReadLock):  #345 (line in Coconut source)
            return fcntl.LOCK_SH  #345 (line in Coconut source)
        if _coconut.isinstance(request, WriteLock):  #346 (line in Coconut source)
            return fcntl.LOCK_EX  #346 (line in Coconut source)
        if _coconut.isinstance(request, Unlock):  #347 (line in Coconut source)
            return fcntl.LOCK_UN  #347 (line in Coconut source)


        raise _coconut.NotImplementedError  #342 (line in Coconut source)
else:  #342 (line in Coconut source)
    @_coconut_match_params('1 request', {"request": 'LockRequest', "return": 'int'})  #342 (line in Coconut source)
    def _lock_operation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #342 (line in Coconut source)
        """What lockf calls a lock."""  #342 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #342 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #342 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #342 (line in Coconut source)
        if not _coconut_match_check_5:  #345 (line in Coconut source)
            if _coconut_match_args_len == 1:  #345 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #345 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, ReadLock):  #345 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, ReadLock, 'ReadLock', 0)  #345 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_5 = True  #345 (line in Coconut source)
            if _coconut_match_check_5:  #345 (line in Coconut source)

                return fcntl.LOCK_SH  #345 (line in Coconut source)

        if not _coconut_match_check_5:  #346 (line in Coconut source)
            if _coconut_match_args_len == 1:  #346 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, WriteLock):  #346 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, WriteLock, 'WriteLock', 0)  #346 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_5 = True  #346 (line in Coconut source)
            if _coconut_match_check_5:  #346 (line in Coconut source)

                return fcntl.LOCK_EX  #346 (line in Coconut source)

        if not _coconut_match_check_5:  #347 (line in Coconut source)
            if _coconut_match_args_len == 1:  #347 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #347 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Unlock):  #347 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_33, Unlock, 'Unlock', 0)  #347 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #347 (line in Coconut source)
                        if not _coconut_match_kwargs:  #347 (line in Coconut source)
                            _coconut_match_check_5 = True  #347 (line in Coconut source)
            if _coconut_match_check_5:  #347 (line in Coconut source)

                return fcntl.LOCK_UN  #347 (line in Coconut source)



        if _coconut_match_check_5 is False:  #342 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lock_operation', _coconut_match_args, _coconut_match_kwargs)  #342 (line in Coconut source)




@_coconut_tco  #350 (line in Coconut source)
def _lock(fd: int, lock: (_coconut.typing.Tuple[LockRequest, SeekMode, int, int]), flags: int) -> T.Any:  #350 (line in Coconut source)
    _coconut_where_request_0, _coconut_where_mode_0, _coconut_where_start_0, _coconut_where_size_0 = lock  #359 (line in Coconut source)
    _coconut_where_operation_0 = _lock_operation(_coconut_where_request_0)  #360 (line in Coconut source)


    return _coconut_tail_call_of(fcntl.lockf)(  #351 (line in Coconut source)
            fd, _coconut_where_operation_0 if  #352 (line in Coconut source)
            _coconut_where_request_0 == Unlock() else _coconut_where_operation_0 | flags,  #353 (line in Coconut source)
            _coconut_where_size_0, _coconut_where_start_0,  #355 (line in Coconut source)
            _whence(_coconut_where_mode_0))  #356 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lock)  #350 (line in Coconut source)


def _who_locks(  #363 (line in Coconut source)
    fd: int,  #364 (line in Coconut source)
    lock: (_coconut.typing.Tuple[LockRequest, SeekMode, int, int])  #365 (line in Coconut source)
    ) -> Maybe[(_coconut.typing.Tuple[int, (_coconut.typing.Tuple[LockRequest, SeekMode, int, int])])]:  #366 (line in Coconut source)
    _coconut_where_request_1, _coconut_where_mode_1, _coconut_where_start_1, _coconut_where_size_1 = lock  #377 (line in Coconut source)
    _coconut_where_linux_0 = _sys.platform.startswith("linux")  #378 (line in Coconut source)
    # (struct flock, whose fields are in another order on BSDs)
    _coconut_where_layout_0 = _struct.Struct("hhqqi4x" if _coconut_where_linux_0 else "qqihh")  #380 (line in Coconut source)
    _coconut_where_wanted_0 = (_lock_type(_coconut_where_request_1), _whence(_coconut_where_mode_1))  #381 (line in Coconut source)
    _coconut_where_found_0 = _coconut_where_layout_0.unpack(  #382 (line in Coconut source)
        fcntl.fcntl(  #383 (line in Coconut source)
            fd,  #384 (line in Coconut source)
            fcntl.F_GETLK,  #385 (line in Coconut source)
            _coconut_where_layout_0.pack(*_coconut_where_wanted_0, _coconut_where_start_1, _coconut_where_size_1, 0) if _coconut_where_linux_0 else _coconut_where_layout_0.pack(_coconut_where_start_1, _coconut_where_size_1, 0, *_coconut_where_wanted_0)))  #386 (line in Coconut source)
    _coconut_where_kind_0, _coconut_where_whence_0, _coconut_where_found_start_0, _coconut_where_found_size_0, _coconut_where_pid_0 = (_coconut_where_found_0 if _coconut_where_linux_0 else (_coconut_where_found_0[3], _coconut_where_found_0[4], _coconut_where_found_0[0], _coconut_where_found_0[1],  #391 (line in Coconut source)
        _coconut_where_found_0[2]))  #392 (line in Coconut source)


    return (nothing if _coconut_where_kind_0 == fcntl.F_UNLCK else T.cast(T.Any, Just)((  #367 (line in Coconut source)
            _coconut_where_pid_0, (  #368 (line in Coconut source)
                ReadLock() if _coconut_where_kind_0 == fcntl.F_RDLCK else WriteLock(),  #370 (line in Coconut source)
                (AbsoluteSeek(), RelativeSeek(), SeekFromEnd())[_coconut_where_whence_0], _coconut_where_found_start_0, _coconut_where_found_size_0))))  #371 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_who_locks)  #363 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def getLock(  #396 (line in Coconut source)
    fd: int,  #397 (line in Coconut source)
    lock: (_coconut.typing.Tuple[LockRequest, SeekMode, int, int])  #398 (line in Coconut source)
    ) -> IO[Maybe[(_coconut.typing.Tuple[int, (_coconut.typing.Tuple[LockRequest, SeekMode, int, int])])]]:  #399 (line in Coconut source)
    """
    getLock :: Fd -> FileLock -> IO (Maybe (ProcessID, FileLock))
    -- the process, if there's one, whose lock is in the way of this one
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("getLock", lambda: _who_locks(fd, lock))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLock)  #396 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def setLock(fd: int, lock: (_coconut.typing.Tuple[LockRequest, SeekMode, int, int])) -> IO[Unit]:  #407 (line in Coconut source)
    """
    setLock :: Fd -> FileLock -> IO ()
    -- locks part of a file, which other processes can't then, or raises an
    --  IOError if one has
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setLock", lambda: _lock(fd, lock, fcntl.LOCK_NB))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLock)  #407 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def waitToSetLock(fd: int, lock: (_coconut.typing.Tuple[LockRequest, SeekMode, int, int])) -> IO[Unit]:  #416 (line in Coconut source)
    """
    waitToSetLock :: Fd -> FileLock -> IO ()
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("waitToSetLock", lambda: _lock(fd, lock, 0))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitToSetLock)  #416 (line in Coconut source)


__all__ = [  #423 (line in Coconut source)
    "AppendOnWrite",  #424 (line in Coconut source)
    "closeFd",  #425 (line in Coconut source)
    "CloseOnExec",  #426 (line in Coconut source)
    "createFile",  #427 (line in Coconut source)
    "createFileAt",  #428 (line in Coconut source)
    "createPipe",  #429 (line in Coconut source)
    "defaultFileFlags",  #430 (line in Coconut source)
    "dup",  #431 (line in Coconut source)
    "dupTo",  #432 (line in Coconut source)
    "FdOption",  #433 (line in Coconut source)
    "fdRead",  #434 (line in Coconut source)
    "fdSeek",  #435 (line in Coconut source)
    "fdToHandle",  #436 (line in Coconut source)
    "fdWrite",  #437 (line in Coconut source)
    "FileLock",  #438 (line in Coconut source)
    "getLock",  #439 (line in Coconut source)
    "handleToFd",  #440 (line in Coconut source)
    "LockRequest",  #441 (line in Coconut source)
    "NonBlockingRead",  #442 (line in Coconut source)
    "openFd",  #443 (line in Coconut source)
    "openFdAt",  #444 (line in Coconut source)
    "OpenFileFlags",  #445 (line in Coconut source)
    "OpenMode",  #446 (line in Coconut source)
    "queryFdOption",  #447 (line in Coconut source)
    "ReadLock",  #448 (line in Coconut source)
    "ReadOnly",  #449 (line in Coconut source)
    "ReadWrite",  #450 (line in Coconut source)
    "setFdOption",  #451 (line in Coconut source)
    "setLock",  #452 (line in Coconut source)
    "stdError",  #453 (line in Coconut source)
    "stdInput",  #454 (line in Coconut source)
    "stdOutput",  #455 (line in Coconut source)
    "SynchronousWrites",  #456 (line in Coconut source)
    "Unlock",  #457 (line in Coconut source)
    "waitToSetLock",  #458 (line in Coconut source)
    "WriteLock",  #459 (line in Coconut source)
    "WriteOnly"]  #460 (line in Coconut source)
