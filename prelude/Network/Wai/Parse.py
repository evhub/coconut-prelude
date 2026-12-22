#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbc84e933

# Compiled with Coconut version 3.4.0-post_dev20
# This file was compiled from ../../../prelude-source/Network/Wai/Parse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Parse (from the wai-extra package): what's in a form that was
sent, and other things about requests.

    params, files = await parseRequestBody(lbsBackEnd, req)
    # params: [(b"name", b"Ann"), ...]
    # files: [(b"photo", FileInfo {fileName = "a.jpg", ..., fileContent = ...}), ...]

There are limits on how big and how many the fields are, but by default not on
how big a file is: see defaultParseRequestBodyOptions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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



import email.message as _email  #13 (line in Coconut source)
import itertools  #14 (line in Coconut source)
import os as _os  #15 (line in Coconut source)
import tempfile as _tempfile  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.io import unIO  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.types import maybe  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import InternalState  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import register  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runInternalState  #21 (line in Coconut source)
from prelude.Data.List import lookup  #22 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseSimpleQuery  #24 (line in Coconut source)
from prelude.Network.Wai import Request  #25 (line in Coconut source)
from prelude.Network.Wai import getRequestBodyChunk  #25 (line in Coconut source)
from prelude.Network.Wai.Header import parseQValueList  #26 (line in Coconut source)


#: type Param = (ByteString, ByteString)
if TYPE_CHECKING:  #30 (line in Coconut source)
    Param: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[bytes, bytes])'  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    Param = _coconut_type_alias('Param', '(_coconut.typing.Tuple[bytes, bytes])', _coconut.globals())  #30 (line in Coconut source)



_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_FileInfo(_coconut.typing.Tuple['bytes', 'bytes', '_coconut_typevar_C_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0]):  #33 (line in Coconut source)
        __match_args__ = ('fileName', 'fileContentType', 'fileContent')  #33 (line in Coconut source)
        def __new__(cls, fileName: 'bytes', fileContentType: 'bytes', fileContent: '_coconut_typevar_C_0'):  #33 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def fileName(self) -> 'bytes':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def fileContentType(self) -> 'bytes':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def fileContent(self) -> '_coconut_typevar_C_0':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_FileInfo(_coconut.typing.NamedTuple("FileInfo", [("fileName", 'bytes'), ("fileContentType", 'bytes'), ("fileContent", '_coconut_typevar_C_0')]), _coconut.typing.Generic[_coconut_typevar_C_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class FileInfo(_coconut_data_fields_FileInfo[_coconut_typevar_C_0], _coconut.typing.Generic[_coconut_typevar_C_0]):  #33 (line in Coconut source)
    """
    data FileInfo c = FileInfo {fileName :: ByteString, fileContentType :: ByteString, fileContent :: c}
    -- (whoever sent it chose its name: don't use it as a path)
    """  #37 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('fileName', 'fileContentType', 'fileContent')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        fileName: bytes  #33 (line in Coconut source)
        fileContentType: bytes  #33 (line in Coconut source)
        fileContent: _coconut_typevar_C_0  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fileName, fileContentType, fileContent,) = _coconut.data_field_getters(3)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    __record_syntax__ = True  #38 (line in Coconut source)


#: type File y = (ByteString, FileInfo y)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fileName', 'fileContentType', 'fileContent'))  #38 (line in Coconut source)

_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #42 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    File: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[bytes, FileInfo[_coconut_typevar_C_1]])'  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    File = _coconut_type_alias('File', '(_coconut.typing.Tuple[bytes, FileInfo[_coconut_typevar_C_1]])', _coconut.globals(), None, None, (_coconut_typevar_C_1,))  #42 (line in Coconut source)

#: type BackEnd a = ByteString -> FileInfo () -> IO ByteString -> IO a
#: -- what to do with a file: given the field's name, about the file, and how
#: --  to get its next piece (b"" at the end)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    BackEnd: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[bytes, FileInfo[Unit], IO[bytes]], IO[_coconut_typevar_C_2]]'  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    BackEnd = _coconut_type_alias('BackEnd', '_coconut.typing.Callable[[bytes, FileInfo[Unit], IO[bytes]], IO[_coconut_typevar_C_2]]', _coconut.globals(), None, None, (_coconut_typevar_C_2,))  #46 (line in Coconut source)



def _pieces(popper: IO[bytes]) -> _coconut.typing.Iterable[bytes]:  #49 (line in Coconut source)
    return iter(lambda: unIO(popper), b"")  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #49 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def lbsBackEnd(_name: bytes, _info: FileInfo[Unit], popper: IO[bytes]) -> IO[bytes]:  #52 (line in Coconut source)
    """
    lbsBackEnd :: Monad m => ignored1 -> ignored2 -> m ByteString -> m ByteString
    -- keeps files in memory
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: b"".join(_pieces(popper)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lbsBackEnd)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def tempFileBackEnd(state: InternalState, _name: bytes, _info: FileInfo[Unit], popper: IO[bytes]) -> IO[str]:  #60 (line in Coconut source)
    """
    tempFileBackEnd :: InternalState -> ignored1 -> ignored2 -> IO ByteString -> IO FilePath
    -- saves files as temporary ones, which are deleted at the end of the
    --  ResourceT that the state is from
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(tempFileBackEndOpts)(IO(_tempfile.gettempdir), "webenc.buf", state, _name, _info, popper)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tempFileBackEnd)  #60 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def tempFileBackEndOpts(  #69 (line in Coconut source)
    get_dir: IO[str], pattern: str, state: InternalState, _name: bytes, _info: FileInfo[Unit], popper: IO[bytes]  #70 (line in Coconut source)
    ) -> IO[str]:  #71 (line in Coconut source)
    """
    tempFileBackEndOpts ::
        IO FilePath -> String -> InternalState -> ignored1 -> ignored2 -> IO ByteString -> IO FilePath
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _save(unIO(get_dir), pattern, state, popper))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tempFileBackEndOpts)  #69 (line in Coconut source)


def _save(directory: str, pattern: str, state: InternalState, popper: IO[bytes]) -> str:  #79 (line in Coconut source)
    fd, path = _tempfile.mkstemp(pattern, dir=directory)  #80 (line in Coconut source)
# (first, in case something goes wrong before the end)
    unIO(runInternalState(register(IO(lambda: _remove(path))), state))  #82 (line in Coconut source)
    with _os.fdopen(fd, "wb") as f:  #83 (line in Coconut source)
        (consume)((map)(f.write, _pieces(popper)))  #84 (line in Coconut source)
    return path  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_save)  #79 (line in Coconut source)


def _remove(path: str) -> Unit:  #88 (line in Coconut source)
    try:  #89 (line in Coconut source)
        _os.remove(path)  #90 (line in Coconut source)
    except FileNotFoundError:  #91 (line in Coconut source)
        pass  #92 (line in Coconut source)
    return ()  #93 (line in Coconut source)


# How much to accept:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove)  #88 (line in Coconut source)


class RequestParseException(Exception):  #98 (line in Coconut source)
    """
    data RequestParseException
        = MaxParamSizeExceeded Int
        | ParamNameTooLong ByteString Int
        | MaxFileNumberExceeded Int
        | FilenameTooLong ByteString Int
        | TooManyHeaderLines Int
        | ...
    -- each of which is a subclass
    """  #108 (line in Coconut source)


class MaxParamSizeExceeded(RequestParseException):  #111 (line in Coconut source)
    """MaxParamSizeExceeded :: Int -> RequestParseException"""  #112 (line in Coconut source)

    def __str__(self) -> str:  #114 (line in Coconut source)
        return "maximum parameter size exceeded: {_coconut_format_0}".format(_coconut_format_0=(self.args[0]))  #114 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #114 (line in Coconut source)

class ParamNameTooLong(RequestParseException):  #117 (line in Coconut source)
    """ParamNameTooLong :: ByteString -> Int -> RequestParseException"""  #118 (line in Coconut source)

    def __str__(self) -> str:  #120 (line in Coconut source)
        return "parameter name {_coconut_format_0!r} is too long: the maximum is {_coconut_format_1}".format(_coconut_format_0=(self.args[0][:64]), _coconut_format_1=(self.args[1]))  #120 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #120 (line in Coconut source)

class MaxFileNumberExceeded(RequestParseException):  #123 (line in Coconut source)
    """MaxFileNumberExceeded :: Int -> RequestParseException"""  #124 (line in Coconut source)

    def __str__(self) -> str:  #126 (line in Coconut source)
        return "maximum number of files exceeded: {_coconut_format_0}".format(_coconut_format_0=(self.args[0]))  #126 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #126 (line in Coconut source)

class MaxFileSizeExceeded(RequestParseException):  #129 (line in Coconut source)
    """MaxFileSizeExceeded :: Int -> RequestParseException"""  #130 (line in Coconut source)

    def __str__(self) -> str:  #132 (line in Coconut source)
        return "maximum size of files exceeded: {_coconut_format_0}".format(_coconut_format_0=(self.args[0]))  #132 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #132 (line in Coconut source)

class TooManyHeaderLines(RequestParseException):  #135 (line in Coconut source)
    """TooManyHeaderLines :: Int -> RequestParseException"""  #136 (line in Coconut source)

    def __str__(self) -> str:  #138 (line in Coconut source)
        return "too many lines in the header of a part: the maximum is {_coconut_format_0}".format(_coconut_format_0=(self.args[0]))  #138 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #138 (line in Coconut source)

class HeaderLineTooLong(RequestParseException):  #141 (line in Coconut source)
    """HeaderLineTooLong :: Int -> RequestParseException"""  #142 (line in Coconut source)

    def __str__(self) -> str:  #144 (line in Coconut source)
        return "a line in the header of a part is too long: the maximum is {_coconut_format_0}".format(_coconut_format_0=(self.args[0]))  #144 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #144 (line in Coconut source)

class ParseRequestBodyOptions(_coconut.typing.NamedTuple("ParseRequestBodyOptions", [("prboKeyLength", 'Maybe[int]'), ("prboMaxNumFiles", 'Maybe[int]'), ("prboMaxFileSize", 'Maybe[int]'), ("prboMaxFilesSize", 'Maybe[int]'), ("prboMaxParmsSize", 'Maybe[int]'), ("prboMaxHeaderLines", 'Maybe[int]'), ("prboMaxHeaderLineLength", 'Maybe[int]')])):  #147 (line in Coconut source)
    """
    data ParseRequestBodyOptions
    -- see defaultParseRequestBodyOptions, and the functions that change it
    """  #159 (line in Coconut source)


#: defaultParseRequestBodyOptions :: ParseRequestBodyOptions
#: -- names of up to 32 bytes, 10 files of any size, 64 KB or so of
#: --  everything else, and headers of up to 32 lines of 8190 bytes
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('prboKeyLength', 'prboMaxNumFiles', 'prboMaxFileSize', 'prboMaxFilesSize', 'prboMaxParmsSize', 'prboMaxHeaderLines', 'prboMaxHeaderLineLength')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        prboKeyLength: Maybe[int]  #147 (line in Coconut source)
        prboMaxNumFiles: Maybe[int]  #147 (line in Coconut source)
        prboMaxFileSize: Maybe[int]  #147 (line in Coconut source)
        prboMaxFilesSize: Maybe[int]  #147 (line in Coconut source)
        prboMaxParmsSize: Maybe[int]  #147 (line in Coconut source)
        prboMaxHeaderLines: Maybe[int]  #147 (line in Coconut source)
        prboMaxHeaderLineLength: Maybe[int]  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prboKeyLength, prboMaxNumFiles, prboMaxFileSize, prboMaxFilesSize, prboMaxParmsSize, prboMaxHeaderLines, prboMaxHeaderLineLength,) = _coconut.data_field_getters(7)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    def __new__(cls,  #147 (line in Coconut source)
        prboKeyLength: Maybe[int]=Just(32),  #148 (line in Coconut source)
        prboMaxNumFiles: Maybe[int]=Just(10),  #149 (line in Coconut source)
        prboMaxFileSize: Maybe[int]=nothing,  #150 (line in Coconut source)
        prboMaxFilesSize: Maybe[int]=nothing,  #151 (line in Coconut source)
        prboMaxParmsSize: Maybe[int]=Just(65336),  #152 (line in Coconut source)
        prboMaxHeaderLines: Maybe[int]=Just(32),  #153 (line in Coconut source)
        prboMaxHeaderLineLength: Maybe[int]=Just(8190)):  #154 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (prboKeyLength, prboMaxNumFiles, prboMaxFileSize, prboMaxFilesSize, prboMaxParmsSize, prboMaxHeaderLines, prboMaxHeaderLineLength))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #147 (line in Coconut source)
        _field_defaults = {"prboKeyLength": __new__.__defaults__[0], "prboMaxNumFiles": __new__.__defaults__[1], "prboMaxFileSize": __new__.__defaults__[2], "prboMaxFilesSize": __new__.__defaults__[3], "prboMaxParmsSize": __new__.__defaults__[4], "prboMaxHeaderLines": __new__.__defaults__[5], "prboMaxHeaderLineLength": __new__.__defaults__[6]}  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prboKeyLength', 'prboMaxNumFiles', 'prboMaxFileSize', 'prboMaxFilesSize', 'prboMaxParmsSize', 'prboMaxHeaderLines', 'prboMaxHeaderLineLength'))  #147 (line in Coconut source)

defaultParseRequestBodyOptions: ParseRequestBodyOptions = ParseRequestBodyOptions()  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)

#: noLimitParseRequestBodyOptions :: ParseRequestBodyOptions
noLimitParseRequestBodyOptions: ParseRequestBodyOptions = ParseRequestBodyOptions(  #168 (line in Coconut source)
    nothing, nothing, nothing, nothing, nothing, nothing, nothing)  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def setMaxRequestKeyLength(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #173 (line in Coconut source)
    """
    setMaxRequestKeyLength :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboKeyLength=Just(n))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestKeyLength)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def clearMaxRequestKeyLength(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #180 (line in Coconut source)
    """
    clearMaxRequestKeyLength :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboKeyLength=nothing)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestKeyLength)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def setMaxRequestNumFiles(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #187 (line in Coconut source)
    """
    setMaxRequestNumFiles :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxNumFiles=Just(n))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestNumFiles)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def clearMaxRequestNumFiles(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #194 (line in Coconut source)
    """
    clearMaxRequestNumFiles :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxNumFiles=nothing)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestNumFiles)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def setMaxRequestFileSize(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #201 (line in Coconut source)
    """
    setMaxRequestFileSize :: Int64 -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    -- of each file
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxFileSize=Just(n))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestFileSize)  #201 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def clearMaxRequestFileSize(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #209 (line in Coconut source)
    """
    clearMaxRequestFileSize :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxFileSize=nothing)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestFileSize)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def setMaxRequestFilesSize(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #216 (line in Coconut source)
    """
    setMaxRequestFilesSize :: Int64 -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    -- of all of the files together
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxFilesSize=Just(n))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestFilesSize)  #216 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def clearMaxRequestFilesSize(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #224 (line in Coconut source)
    """
    clearMaxRequestFilesSize :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxFilesSize=nothing)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestFilesSize)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def setMaxRequestParmsSize(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #231 (line in Coconut source)
    """
    setMaxRequestParmsSize :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    -- of everything that isn't a file
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxParmsSize=Just(n))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestParmsSize)  #231 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def clearMaxRequestParmsSize(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #239 (line in Coconut source)
    """
    clearMaxRequestParmsSize :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxParmsSize=nothing)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestParmsSize)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def setMaxHeaderLines(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #246 (line in Coconut source)
    """
    setMaxHeaderLines :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxHeaderLines=Just(n))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxHeaderLines)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def clearMaxHeaderLines(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #253 (line in Coconut source)
    """
    clearMaxHeaderLines :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxHeaderLines=nothing)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxHeaderLines)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def setMaxHeaderLineLength(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #260 (line in Coconut source)
    """
    setMaxHeaderLineLength :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxHeaderLineLength=Just(n))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxHeaderLineLength)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def clearMaxHeaderLineLength(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #267 (line in Coconut source)
    """
    clearMaxHeaderLineLength :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxHeaderLineLength=nothing)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxHeaderLineLength)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _limit(n: Maybe[int]) -> float:  #274 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(float("inf"), float, n)  #274 (line in Coconut source)


# Headers:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #274 (line in Coconut source)


def parseContentType(s: bytes) -> (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]]):  #279 (line in Coconut source)
    """
    parseContentType :: ByteString -> (ByteString, [(ByteString, ByteString)])
    -- parseContentType(b"text/html; charset=utf-8") == (b"text/html", [(b"charset", b"utf-8")])
    """  #283 (line in Coconut source)
    message = _email.Message()  #284 (line in Coconut source)
# (which deals with what's in quotation marks)
    message["Content-Type"] = s.decode("latin-1").replace("\r", " ").replace("\n", " ")  # NOQA (how it's parsed)  #286 (line in Coconut source)
    found = message.get_params([], unquote=True) or [("", ""),]  #287 (line in Coconut source)
    return (found[0][0].encode("latin-1"), [(name.encode("latin-1"), _param_value(value)) for name, value in found[1:]])  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseContentType)  #279 (line in Coconut source)


if TYPE_CHECKING:  #291 (line in Coconut source)
    @_coconut_tco  #291 (line in Coconut source)
    def _param_value(value: _coconut.typing.Union[str, (_coconut.typing.Tuple[str, str, str])]) -> bytes:  #291 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #291 (line in Coconut source)
else:  #291 (line in Coconut source)
    @_coconut_tco  #291 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": '_coconut.typing.Union[str, (_coconut.typing.Tuple[str, str, str])]', "return": 'bytes'})  #292 (line in Coconut source)
    def _param_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #291 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #291 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #291 (line in Coconut source)

        if TYPE_CHECKING:  #291 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #291 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #291 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #291 (line in Coconut source)
        if not _coconut_match_check_0:  #293 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #293 (line in Coconut source)
            if TYPE_CHECKING:  #293 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #293 (line in Coconut source)
                value = _coconut_sentinel  #293 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #293 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #293 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_0  #293 (line in Coconut source)
                    if not _coconut_match_kwargs:  #293 (line in Coconut source)
                        _coconut_match_check_0 = True  #293 (line in Coconut source)
            if _coconut_match_check_0:  #293 (line in Coconut source)
                value = _coconut_match_set_name_value  #293 (line in Coconut source)
# (filename*=UTF-8''...)
                return _coconut_tail_call_of(value.encode)("latin-1")  #293 (line in Coconut source)


        if not _coconut_match_check_0:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #295 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #295 (line in Coconut source)
                value = _coconut_sentinel  #295 (line in Coconut source)
            if _coconut_match_args_len == 1:  #295 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #295 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3):  #295 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_1[2]  #295 (line in Coconut source)
                    if not _coconut_match_kwargs:  #295 (line in Coconut source)
                        _coconut_match_check_0 = True  #295 (line in Coconut source)
            if _coconut_match_check_0:  #295 (line in Coconut source)
                value = _coconut_match_set_name_value  #295 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #295 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _param_value:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #295 (line in Coconut source)

                return _coconut_tail_call_of(value.encode)("latin-1")  #295 (line in Coconut source)



        if _coconut_match_check_0 is False:  #291 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _param_value:', _coconut_match_args)  #291 (line in Coconut source)




def parseHttpAccept(s: bytes) -> _coconut.typing.Sequence[bytes]:  #298 (line in Coconut source)
    """
    parseHttpAccept :: ByteString -> [ByteString]
    -- the types in an Accept header, most wanted first (and most specific
    --  first, among those wanted as much)
    """  #303 (line in Coconut source)
    return (list)((map)(_coconut.operator.itemgetter((0)), (sorted)(_qualities(s), key=_preference)))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHttpAccept)  #298 (line in Coconut source)


def _qualities(s: bytes) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, int])]:  #307 (line in Coconut source)
    return [(value, maybe(1000, ident, quality)) for value, quality in parseQValueList(s)]  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_qualities)  #307 (line in Coconut source)


def _preference(item: (_coconut.typing.Tuple[bytes, int])) -> (_coconut.typing.Tuple[int, int]):  #311 (line in Coconut source)
    return (-item[1], item[0].count(b"*") - item[0].count(b";"))  #311 (line in Coconut source)


# Bodies:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_preference)  #311 (line in Coconut source)


class _coconut_union_RequestBodyType(_coconut.union_base):  #316 (line in Coconut source)
    """
    data RequestBodyType = UrlEncoded | Multipart ByteString
    -- the two ways that a form can be sent (the second has what separates its
    --  parts)
    """  #321 (line in Coconut source)
    __slots__ = ()  #316 (line in Coconut source)
    if TYPE_CHECKING:  #316 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UrlEncoded], _coconut.typing.Type[Multipart]], ...]]'  #316 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RequestBodyType]]'  #316 (line in Coconut source)
    else:  #316 (line in Coconut source)
        _coconut_union_variants = ('UrlEncoded', 'Multipart')  #316 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RequestBodyType'))(_coconut_union_RequestBodyType)  #316 (line in Coconut source)
class UrlEncoded(_coconut_union_RequestBodyType, _coconut.collections.namedtuple("UrlEncoded", ()), _coconut.union_variant):  #322 (line in Coconut source)
    __slots__ = ()  #322 (line in Coconut source)
    _coconut_is_data = True  #322 (line in Coconut source)
    __match_args__ = ()  #322 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #322 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #322 (line in Coconut source)
    def __eq__(self, other):  #322 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #322 (line in Coconut source)
    def __hash__(self):  #322 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #322 (line in Coconut source)
    if not TYPE_CHECKING:  #322 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #322 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #322 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #322 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #322 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #322 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #322 (line in Coconut source)

class Multipart(_coconut_union_RequestBodyType, _coconut.typing.NamedTuple("Multipart", [("boundary", 'bytes')]), _coconut.union_variant):  #323 (line in Coconut source)
    __slots__ = ()  #323 (line in Coconut source)
    _coconut_is_data = True  #323 (line in Coconut source)
    __match_args__ = ('boundary',)  #323 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #323 (line in Coconut source)
    def __eq__(self, other):  #323 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #323 (line in Coconut source)
    def __hash__(self):  #323 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #323 (line in Coconut source)
    if not TYPE_CHECKING:  #323 (line in Coconut source)
        boundary: bytes  #323 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #323 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #323 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #323 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #323 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #323 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (boundary,) = _coconut.data_field_getters(1)  #323 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #323 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('boundary',))  #323 (line in Coconut source)


if TYPE_CHECKING:  #316 (line in Coconut source)
    RequestBodyType = UrlEncoded | Multipart  #316 (line in Coconut source)
else:  #316 (line in Coconut source)
    _coconut_union_RequestBodyType.__union_variants__ = (UrlEncoded, Multipart)  #316 (line in Coconut source)
    _coconut_union_RequestBodyType.__union__ = _coconut_union_RequestBodyType  #316 (line in Coconut source)
    RequestBodyType = _coconut_union_RequestBodyType  #316 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def getRequestBodyType(req: Request) -> Maybe[RequestBodyType]:  #326 (line in Coconut source)
    """
    getRequestBodyType :: Request -> Maybe RequestBodyType
    """  #329 (line in Coconut source)
    content_type, attrs = parseContentType(maybe(b"", ident, lookup(hContentType, req.requestHeaders)))  #330 (line in Coconut source)
    _coconut_case_match_to_0 = content_type.lower()  #331 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #332 (line in Coconut source)
    if TYPE_CHECKING:  #332 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #332 (line in Coconut source)
    if _coconut_case_match_to_0 == b"application/x-www-form-urlencoded":  #332 (line in Coconut source)
        _coconut_case_match_check_0 = True  #332 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #332 (line in Coconut source)
        return _coconut_tail_call_of(Just)(UrlEncoded())  #333 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #334 (line in Coconut source)
        if TYPE_CHECKING:  #334 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #334 (line in Coconut source)
        if _coconut_case_match_to_0 == b"multipart/form-data":  #334 (line in Coconut source)
            _coconut_case_match_check_0 = True  #334 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #334 (line in Coconut source)
            return _coconut_tail_call_of(maybe)(nothing, _coconut_base_compose(Multipart, (Just, 0, False)), lookup(b"boundary", attrs))  #335 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #336 (line in Coconut source)
        return nothing  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestBodyType)  #326 (line in Coconut source)


_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def parseRequestBody(back_end: BackEnd[_coconut_typevar_C_3], req: Request) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[_coconut_typevar_C_3]]])]:  #340 (line in Coconut source)
    """
    parseRequestBody :: BackEnd y -> Request -> IO ([Param], [File y])
    -- a form's fields and files. ([], []) if it isn't a form.
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(parseRequestBodyEx)(defaultParseRequestBodyOptions, back_end, req)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequestBody)  #340 (line in Coconut source)


_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def parseRequestBodyEx(options: ParseRequestBodyOptions, back_end: BackEnd[_coconut_typevar_C_4], req: Request) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[_coconut_typevar_C_4]]])]:  #348 (line in Coconut source)
    """
    parseRequestBodyEx :: ParseRequestBodyOptions -> BackEnd y -> Request -> IO ([Param], [File y])
    """  #351 (line in Coconut source)
    _coconut_case_match_to_1 = getRequestBodyType(req)  #352 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #353 (line in Coconut source)
    if TYPE_CHECKING:  #353 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #353 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #353 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  #353 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #353 (line in Coconut source)
            _coconut_case_match_check_1 = True  #353 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #353 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(([], []))  #353 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #354 (line in Coconut source)
        if TYPE_CHECKING:  #354 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #354 (line in Coconut source)
            _coconut_match_set_name_body_type = _coconut_sentinel  #354 (line in Coconut source)
            body_type = _coconut_sentinel  #354 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #354 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  #354 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #354 (line in Coconut source)
                _coconut_match_set_name_body_type = _coconut_match_temp_3[0]  #354 (line in Coconut source)
                _coconut_case_match_check_1 = True  #354 (line in Coconut source)
        if _coconut_case_match_check_1:  #354 (line in Coconut source)
            body_type = _coconut_match_set_name_body_type  #354 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #354 (line in Coconut source)
            return _coconut_tail_call_of(sinkRequestBodyEx)(options, back_end, body_type, getRequestBodyChunk(req))  #354 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #352 (line in Coconut source)
        if TYPE_CHECKING:  #352 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #352 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing) or _coconut.isinstance(_coconut_case_match_to_1, Just):  #352 (line in Coconut source)
                _coconut.match_already_handled()  #352 (line in Coconut source)
            else:  #352 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #352 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #352 (line in Coconut source)

    raise _coconut_MatchError('match getRequestBodyType(req):', _coconut_case_match_to_1)  #352 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequestBodyEx)  #348 (line in Coconut source)


_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #357 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def sinkRequestBody(back_end: BackEnd[_coconut_typevar_C_5], body_type: RequestBodyType, popper: IO[bytes]) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[_coconut_typevar_C_5]]])]:  #357 (line in Coconut source)
    """
    sinkRequestBody :: BackEnd y -> RequestBodyType -> IO ByteString -> IO ([Param], [File y])
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(sinkRequestBodyEx)(defaultParseRequestBodyOptions, back_end, body_type, popper)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkRequestBody)  #357 (line in Coconut source)


_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def sinkRequestBodyEx(  #364 (line in Coconut source)
    options: ParseRequestBodyOptions, back_end: BackEnd[_coconut_typevar_C_6], body_type: RequestBodyType, popper: IO[bytes]  #365 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[_coconut_typevar_C_6]]])]:  #366 (line in Coconut source)
    """
    sinkRequestBodyEx ::
        ParseRequestBodyOptions -> BackEnd y -> RequestBodyType -> IO ByteString -> IO ([Param], [File y])
    """  #370 (line in Coconut source)
    _coconut_case_match_to_2 = body_type  #371 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #372 (line in Coconut source)
    if TYPE_CHECKING:  #372 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #372 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, UrlEncoded):  #372 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is UrlEncoded and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, UrlEncoded, 'UrlEncoded', 0)  #372 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #372 (line in Coconut source)
            _coconut_case_match_check_2 = True  #372 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #372 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (_url_encoded(options, popper), []))  #372 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #373 (line in Coconut source)
        if TYPE_CHECKING:  #373 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #373 (line in Coconut source)
            _coconut_match_set_name_boundary = _coconut_sentinel  #373 (line in Coconut source)
            boundary = _coconut_sentinel  #373 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Multipart):  #373 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Multipart and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Multipart, 'Multipart', 1)  #373 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #373 (line in Coconut source)
                _coconut_match_set_name_boundary = _coconut_match_temp_5[0]  #373 (line in Coconut source)
                _coconut_case_match_check_2 = True  #373 (line in Coconut source)
        if _coconut_case_match_check_2:  #373 (line in Coconut source)
            boundary = _coconut_match_set_name_boundary  #373 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #373 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: _Parts(options, back_end, boundary, popper).parse())  #373 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #371 (line in Coconut source)
        if TYPE_CHECKING:  #371 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #371 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, UrlEncoded) or _coconut.isinstance(_coconut_case_match_to_2, Multipart):  #371 (line in Coconut source)
                _coconut.match_already_handled()  #371 (line in Coconut source)
            else:  #371 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #371 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #371 (line in Coconut source)

    raise _coconut_MatchError('match body_type:', _coconut_case_match_to_2)  #371 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkRequestBodyEx)  #364 (line in Coconut source)


def _url_encoded(options: ParseRequestBodyOptions, popper: IO[bytes]) -> _coconut.typing.Sequence[Param]:  #376 (line in Coconut source)
    limit = _limit(options.prboMaxParmsSize)  #377 (line in Coconut source)
    body = b"".join(_up_to(limit, MaxParamSizeExceeded, _pieces(popper)))  #378 (line in Coconut source)
    return [((_coconut_comma_op))(_check_name(options, name), value) for name, value in parseSimpleQuery(body)]  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_url_encoded)  #376 (line in Coconut source)


def _up_to(limit: float, error: _coconut.typing.Callable[[T.Any], Exception], pieces: _coconut.typing.Iterable[bytes]) -> _coconut.typing.Iterable[bytes]:  #382 (line in Coconut source)
    """The pieces, unless there's more than limit."""  #383 (line in Coconut source)
    seen, checked = itertools.tee(pieces)  #384 (line in Coconut source)
    totals = (itertools.accumulate)((map)(len, seen))  #385 (line in Coconut source)
    return map(lambda piece, total: piece if total <= limit else _raise(error(int(limit))), checked, totals)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_up_to)  #382 (line in Coconut source)


def _raise(exc: Exception) -> T.Any:  #389 (line in Coconut source)
    raise exc  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #389 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _check_name(options: ParseRequestBodyOptions, name: bytes) -> bytes:  #393 (line in Coconut source)
    _coconut_where_limit_0 = _limit(options.prboKeyLength)  #395 (line in Coconut source)


    if len(name) <= _coconut_where_limit_0:  #394 (line in Coconut source)
        return name  #394 (line in Coconut source)
    return _coconut_tail_call_of(_raise)(ParamNameTooLong(name, int(_coconut_where_limit_0)))  #394 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_name)  #393 (line in Coconut source)


class _Parts():  #398 (line in Coconut source)
    """
    A parser of a multipart body, which only has as much of it in memory as it
    needs to look for the next boundary in.
    """  #402 (line in Coconut source)
    __slots__ = ("options", "back_end", "delimiter", "pieces", "buffer", "sizes")  #403 (line in Coconut source)

    def __init__(self, options: ParseRequestBodyOptions, back_end: T.Any, boundary: bytes, popper: IO[bytes]) -> None:  #405 (line in Coconut source)
        self.options = options  # NOQA (a parser's state)  #406 (line in Coconut source)
        self.back_end = back_end  # NOQA (a parser's state)  #407 (line in Coconut source)
        self.delimiter = b"\r\n--" + boundary  # NOQA (a parser's state)  #408 (line in Coconut source)
        self.pieces = iter(_pieces(popper))  # NOQA (a parser's state)  #409 (line in Coconut source)
# (the first one doesn't need to have a line before it)
        self.buffer = bytearray(b"\r\n")  # NOQA (what's been read, but not used)  #411 (line in Coconut source)
        self.sizes = {"params": 0, "files": 0}  # NOQA (how much there's been)  #412 (line in Coconut source)


    def _more(self) -> bool:  #414 (line in Coconut source)
        """Read another piece, if there is one."""  #415 (line in Coconut source)
        piece = next(self.pieces, b"")  #416 (line in Coconut source)
        self.buffer.extend(piece)  #417 (line in Coconut source)
        return bool(piece)  #418 (line in Coconut source)


    def _take(self, n: int) -> bytes:  #420 (line in Coconut source)
        taken = bytes(self.buffer[:n])  #421 (line in Coconut source)
        del self.buffer[:n]  # NOQA (a parser's state)  #422 (line in Coconut source)
        return taken  #423 (line in Coconut source)


    def _until_delimiter(self) -> _coconut.typing.Iterable[bytes]:  #425 (line in Coconut source)
        """What comes before the next boundary, in pieces."""  #426 (line in Coconut source)
        def more() -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, T.Any])]:  #427 (line in Coconut source)
            at = self.buffer.find(self.delimiter)  #428 (line in Coconut source)
            if at == 0:  #429 (line in Coconut source)
                return None  #430 (line in Coconut source)
# (the end of what there is could be the start of a boundary)
            ready = at if at > 0 else len(self.buffer) - len(self.delimiter)  #432 (line in Coconut source)
            if ready > 0:  #433 (line in Coconut source)
                return (self._take(ready), ())  #434 (line in Coconut source)
            if not self._more():  #435 (line in Coconut source)
# (it ended without one)
                return (self._take(len(self.buffer)), ()) if self.buffer else None  #437 (line in Coconut source)
            return (b"", ())  #438 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(more, None, {"_coconut": lambda: _coconut, "bytes": lambda: bytes, "T": lambda: T})  #427 (line in Coconut source)


        return (filter)(bool, unfold(lambda _: more(), ()))  #439 (line in Coconut source)


    @_coconut_tco  #441 (line in Coconut source)
    def _line(self) -> _coconut.typing.Optional[bytes]:  #441 (line in Coconut source)
        """The next line, or None at the end."""  #442 (line in Coconut source)
        limit = _limit(self.options.prboMaxHeaderLineLength)  #443 (line in Coconut source)
        while b"\n" not in self.buffer:  #444 (line in Coconut source)
            if len(self.buffer) > limit:  #445 (line in Coconut source)
                raise HeaderLineTooLong(int(limit))  #446 (line in Coconut source)
            if not self._more():  #447 (line in Coconut source)
                return None  #448 (line in Coconut source)
        line = self._take(self.buffer.index(b"\n") + 1).rstrip(b"\r\n")  #449 (line in Coconut source)
        if len(line) <= limit:  #450 (line in Coconut source)
            return line  #450 (line in Coconut source)
        return _coconut_tail_call_of(_raise)(HeaderLineTooLong(int(limit)))  #450 (line in Coconut source)


    def _headers(self) -> _coconut.typing.Optional[T.Mapping[bytes, bytes]]:  #452 (line in Coconut source)
        """The header of a part, by its names in lowercase."""  #453 (line in Coconut source)
        limit = _limit(self.options.prboMaxHeaderLines)  #454 (line in Coconut source)
        lines = list((_up_to_lines)(limit, itertools.takewhile(bool, iter(self._line, None))))  #455 (line in Coconut source)
        return {name.strip().lower(): value.strip() for name, _colon, value in map(_coconut.operator.methodcaller("partition", b":"), lines)} or None  #456 (line in Coconut source)


    def _counting(self, kind: str, own: float, total: float, error: _coconut.typing.Callable[[T.Any], Exception], pieces: _coconut.typing.Iterable[bytes]) -> _coconut.typing.Iterable[bytes]:  #458 (line in Coconut source)
        """The pieces, unless they're more than own, or make more than total of their kind."""  #459 (line in Coconut source)
        left = total - self.sizes[kind]  #460 (line in Coconut source)
        limit = min(own, left)  #461 (line in Coconut source)
        def counted(piece: bytes) -> bytes:  #462 (line in Coconut source)
            self.sizes[kind] += len(piece)  # NOQA (a parser's state)  #463 (line in Coconut source)
            return piece  #464 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted, None, {"bytes": lambda: bytes})  #462 (line in Coconut source)


        return map(counted, _up_to(limit, lambda _: error(int(own if own <= left else total)), pieces))  #465 (line in Coconut source)


    def parse(self) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[T.Any]]]):  #467 (line in Coconut source)
# (whatever's before the first boundary is ignored)
        consume(self._until_delimiter())  #469 (line in Coconut source)
        parts = list(unfold(lambda _: self._part(), ()))  #470 (line in Coconut source)
        return (  #471 (line in Coconut source)
            [value for is_file, value in parts if is_file is False],  #472 (line in Coconut source)
            [value for is_file, value in parts if is_file is True])  #473 (line in Coconut source)


    def _part(self) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut.typing.Optional[bool], T.Any]), T.Any])]:  #476 (line in Coconut source)
        """The next part, as whether it's a file and what it is, or None after the last one."""  #477 (line in Coconut source)
        self._take(len(self.delimiter))  #478 (line in Coconut source)
        after = self._line()  #479 (line in Coconut source)
        if after is None or after.startswith(b"--"):  #480 (line in Coconut source)
# (whatever's after the last one is ignored too, but it has to be read)
            self.buffer.clear()  #482 (line in Coconut source)
            consume(self.pieces)  #483 (line in Coconut source)
            return None  #484 (line in Coconut source)
        headers = self._headers()  #485 (line in Coconut source)
        found = self._found(({} if headers is None else headers), self._until_delimiter())  #486 (line in Coconut source)
        return (found, ())  #487 (line in Coconut source)


    def _found(self, headers: T.Mapping[bytes, bytes], pieces: _coconut.typing.Iterable[bytes]) -> (_coconut.typing.Tuple[_coconut.typing.Optional[bool], T.Any]):  #489 (line in Coconut source)
        options = self.options  #490 (line in Coconut source)
        attrs = parseContentType(headers.get(b"content-disposition", b""))[1]  #491 (line in Coconut source)
        found = lookup(b"name", attrs)  #492 (line in Coconut source)
# (one without a name is ignored)
        if (isinstance)(found, Nothing):  #494 (line in Coconut source)
            consume(pieces)  #495 (line in Coconut source)
            return (None, None)  #496 (line in Coconut source)
        name = _check_name(options, found.x)  #497 (line in Coconut source)
        _coconut_case_match_to_3 = lookup(b"filename", attrs)  #498 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #499 (line in Coconut source)
        if TYPE_CHECKING:  #499 (line in Coconut source)
            _coconut_match_set_name_file_name = _coconut_sentinel  #499 (line in Coconut source)
            file_name = _coconut_sentinel  #499 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Just):  #499 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  #499 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #499 (line in Coconut source)
                _coconut_match_set_name_file_name = _coconut_match_temp_6[0]  #499 (line in Coconut source)
                _coconut_case_match_check_3 = True  #499 (line in Coconut source)
        if _coconut_case_match_check_3:  #499 (line in Coconut source)
            file_name = _coconut_match_set_name_file_name  #499 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #499 (line in Coconut source)
            return (True, self._file(name, file_name, headers.get(b"content-type", b"application/octet-stream"), pieces))  #500 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #501 (line in Coconut source)
            limit = _limit(options.prboMaxParmsSize)  #502 (line in Coconut source)
            return (False, (name, b"".join(self._counting("params", limit, limit, MaxParamSizeExceeded, pieces))))  #503 (line in Coconut source)


    def _file(self, name: bytes, file_name: bytes, content_type: bytes, pieces: _coconut.typing.Iterable[bytes]) -> File[T.Any]:  #505 (line in Coconut source)
        options = self.options  #506 (line in Coconut source)
        limit = _limit(options.prboMaxNumFiles)  #507 (line in Coconut source)
        self.sizes["number"] = self.sizes.get("number", 0) + 1  # NOQA (a parser's state)  #508 (line in Coconut source)
        if self.sizes["number"] > limit:  #509 (line in Coconut source)
            raise MaxFileNumberExceeded(int(limit))  #510 (line in Coconut source)
        counted = iter(self._counting(  #511 (line in Coconut source)
            "files", _limit(options.prboMaxFileSize), _limit(options.prboMaxFilesSize), MaxFileSizeExceeded, pieces))  #512 (line in Coconut source)
        contents = unIO(self.back_end(name, FileInfo(file_name, content_type, ()), IO(lambda: next(counted, b""))))  #514 (line in Coconut source)
# (it might not have wanted all of it)
        consume(counted)  #516 (line in Coconut source)
        return (name, FileInfo(file_name, content_type, contents))  #517 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #517 (line in Coconut source)

def _up_to_lines(limit: float, lines: _coconut.typing.Iterable[bytes]) -> _coconut.typing.Iterable[bytes]:  #520 (line in Coconut source)
    return map(lambda i, line: line if i < limit else _raise(TooManyHeaderLines(int(limit))), count(), lines)  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_up_to_lines)  #520 (line in Coconut source)


__all__ = [  #524 (line in Coconut source)
    "FileInfo",  #525 (line in Coconut source)
    "lbsBackEnd",  #526 (line in Coconut source)
    "tempFileBackEnd",  #527 (line in Coconut source)
    "tempFileBackEndOpts",  #528 (line in Coconut source)
    "RequestParseException",  #529 (line in Coconut source)
    "MaxParamSizeExceeded",  #530 (line in Coconut source)
    "ParamNameTooLong",  #531 (line in Coconut source)
    "MaxFileNumberExceeded",  #532 (line in Coconut source)
    "MaxFileSizeExceeded",  #533 (line in Coconut source)
    "TooManyHeaderLines",  #534 (line in Coconut source)
    "HeaderLineTooLong",  #535 (line in Coconut source)
    "ParseRequestBodyOptions",  #536 (line in Coconut source)
    "defaultParseRequestBodyOptions",  #537 (line in Coconut source)
    "noLimitParseRequestBodyOptions",  #538 (line in Coconut source)
    "setMaxRequestKeyLength",  #539 (line in Coconut source)
    "clearMaxRequestKeyLength",  #540 (line in Coconut source)
    "setMaxRequestNumFiles",  #541 (line in Coconut source)
    "clearMaxRequestNumFiles",  #542 (line in Coconut source)
    "setMaxRequestFileSize",  #543 (line in Coconut source)
    "clearMaxRequestFileSize",  #544 (line in Coconut source)
    "setMaxRequestFilesSize",  #545 (line in Coconut source)
    "clearMaxRequestFilesSize",  #546 (line in Coconut source)
    "setMaxRequestParmsSize",  #547 (line in Coconut source)
    "clearMaxRequestParmsSize",  #548 (line in Coconut source)
    "setMaxHeaderLines",  #549 (line in Coconut source)
    "clearMaxHeaderLines",  #550 (line in Coconut source)
    "setMaxHeaderLineLength",  #551 (line in Coconut source)
    "clearMaxHeaderLineLength",  #552 (line in Coconut source)
    "parseContentType",  #553 (line in Coconut source)
    "parseHttpAccept",  #554 (line in Coconut source)
    "RequestBodyType",  #555 (line in Coconut source)
    "getRequestBodyType",  #556 (line in Coconut source)
    "parseRequestBody",  #557 (line in Coconut source)
    "parseRequestBodyEx",  #558 (line in Coconut source)
    "sinkRequestBody",  #559 (line in Coconut source)
    "sinkRequestBodyEx",  #560 (line in Coconut source)
    "Param",  #561 (line in Coconut source)
    "File",  #562 (line in Coconut source)
    "BackEnd",  #563 (line in Coconut source)
    "UrlEncoded",  #564 (line in Coconut source)
    "Multipart"]  #565 (line in Coconut source)
