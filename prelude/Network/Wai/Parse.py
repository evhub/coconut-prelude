#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4356e16f

# Compiled with Coconut version 3.4.0-post_dev37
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
    Param = _coconut.TypeAliasType("Param", '(_coconut.typing.Tuple[bytes, bytes])')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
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
    File = _coconut.TypeAliasType("File", '(_coconut.typing.Tuple[bytes, FileInfo[_coconut_typevar_C_1]])', type_params=(_coconut_typevar_C_1,))  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    File = _coconut_type_alias('File', '(_coconut.typing.Tuple[bytes, FileInfo[_coconut_typevar_C_1]])', _coconut.globals(), None, None, (_coconut_typevar_C_1,))  #42 (line in Coconut source)

#: type BackEnd a = ByteString -> FileInfo () -> IO ByteString -> IO a
#: -- what to do with a file: given the field's name, about the file, and how
#: --  to get its next piece (b"" at the end)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    BackEnd = _coconut.TypeAliasType("BackEnd", '_coconut.typing.Callable[[bytes, FileInfo[Unit], IO[bytes]], IO[_coconut_typevar_C_2]]', type_params=(_coconut_typevar_C_2,))  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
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
        (  #84 (line in Coconut source)
            (consume)(  #87 (line in Coconut source)
            (map)(f.write,  #86 (line in Coconut source)
            _pieces(popper))))  #85 (line in Coconut source)
    return path  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_save)  #79 (line in Coconut source)


def _remove(path: str) -> Unit:  #92 (line in Coconut source)
    try:  #93 (line in Coconut source)
        _os.remove(path)  #94 (line in Coconut source)
    except FileNotFoundError:  #95 (line in Coconut source)
        pass  #96 (line in Coconut source)
    return ()  #97 (line in Coconut source)


# How much to accept:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove)  #92 (line in Coconut source)


class RequestParseException(Exception):  #103 (line in Coconut source)
    """
    data RequestParseException
        = MaxParamSizeExceeded Int
        | ParamNameTooLong ByteString Int
        | MaxFileNumberExceeded Int
        | FilenameTooLong ByteString Int
        | TooManyHeaderLines Int
        | ...
    -- each of which is a subclass
    """  #113 (line in Coconut source)


class MaxParamSizeExceeded(RequestParseException):  #116 (line in Coconut source)
    """MaxParamSizeExceeded :: Int -> RequestParseException"""  #117 (line in Coconut source)

    def __str__(self) -> str:  #119 (line in Coconut source)
        return f"maximum parameter size exceeded: {self.args[0]}"  #119 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #119 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #119 (line in Coconut source)

class ParamNameTooLong(RequestParseException):  #122 (line in Coconut source)
    """ParamNameTooLong :: ByteString -> Int -> RequestParseException"""  #123 (line in Coconut source)

    def __str__(self) -> str:  #125 (line in Coconut source)
        return f"parameter name {self.args[0][:64]!r} is too long: the maximum is {self.args[1]}"  #125 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #125 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #125 (line in Coconut source)

class MaxFileNumberExceeded(RequestParseException):  #128 (line in Coconut source)
    """MaxFileNumberExceeded :: Int -> RequestParseException"""  #129 (line in Coconut source)

    def __str__(self) -> str:  #131 (line in Coconut source)
        return f"maximum number of files exceeded: {self.args[0]}"  #131 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #131 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #131 (line in Coconut source)

class MaxFileSizeExceeded(RequestParseException):  #134 (line in Coconut source)
    """MaxFileSizeExceeded :: Int -> RequestParseException"""  #135 (line in Coconut source)

    def __str__(self) -> str:  #137 (line in Coconut source)
        return f"maximum size of files exceeded: {self.args[0]}"  #137 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #137 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #137 (line in Coconut source)

class TooManyHeaderLines(RequestParseException):  #140 (line in Coconut source)
    """TooManyHeaderLines :: Int -> RequestParseException"""  #141 (line in Coconut source)

    def __str__(self) -> str:  #143 (line in Coconut source)
        return f"too many lines in the header of a part: the maximum is {self.args[0]}"  #143 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #143 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #143 (line in Coconut source)

class HeaderLineTooLong(RequestParseException):  #146 (line in Coconut source)
    """HeaderLineTooLong :: Int -> RequestParseException"""  #147 (line in Coconut source)

    def __str__(self) -> str:  #149 (line in Coconut source)
        return f"a line in the header of a part is too long: the maximum is {self.args[0]}"  #149 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #149 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #149 (line in Coconut source)

class ParseRequestBodyOptions(_coconut.typing.NamedTuple("ParseRequestBodyOptions", [("prboKeyLength", 'Maybe[int]'), ("prboMaxNumFiles", 'Maybe[int]'), ("prboMaxFileSize", 'Maybe[int]'), ("prboMaxFilesSize", 'Maybe[int]'), ("prboMaxParmsSize", 'Maybe[int]'), ("prboMaxHeaderLines", 'Maybe[int]'), ("prboMaxHeaderLineLength", 'Maybe[int]')])):  #152 (line in Coconut source)
    """
    data ParseRequestBodyOptions
    -- see defaultParseRequestBodyOptions, and the functions that change it
    """  #164 (line in Coconut source)


#: defaultParseRequestBodyOptions :: ParseRequestBodyOptions
#: -- names of up to 32 bytes, 10 files of any size, 64 KB or so of
#: --  everything else, and headers of up to 32 lines of 8190 bytes
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('prboKeyLength', 'prboMaxNumFiles', 'prboMaxFileSize', 'prboMaxFilesSize', 'prboMaxParmsSize', 'prboMaxHeaderLines', 'prboMaxHeaderLineLength')  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        prboKeyLength: Maybe[int]  #152 (line in Coconut source)
        prboMaxNumFiles: Maybe[int]  #152 (line in Coconut source)
        prboMaxFileSize: Maybe[int]  #152 (line in Coconut source)
        prboMaxFilesSize: Maybe[int]  #152 (line in Coconut source)
        prboMaxParmsSize: Maybe[int]  #152 (line in Coconut source)
        prboMaxHeaderLines: Maybe[int]  #152 (line in Coconut source)
        prboMaxHeaderLineLength: Maybe[int]  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prboKeyLength, prboMaxNumFiles, prboMaxFileSize, prboMaxFilesSize, prboMaxParmsSize, prboMaxHeaderLines, prboMaxHeaderLineLength,) = _coconut.data_field_getters(7)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    def __new__(cls,  #152 (line in Coconut source)
        prboKeyLength: Maybe[int]=Just(32),  #153 (line in Coconut source)
        prboMaxNumFiles: Maybe[int]=Just(10),  #154 (line in Coconut source)
        prboMaxFileSize: Maybe[int]=nothing,  #155 (line in Coconut source)
        prboMaxFilesSize: Maybe[int]=nothing,  #156 (line in Coconut source)
        prboMaxParmsSize: Maybe[int]=Just(65336),  #157 (line in Coconut source)
        prboMaxHeaderLines: Maybe[int]=Just(32),  #158 (line in Coconut source)
        prboMaxHeaderLineLength: Maybe[int]=Just(8190)):  #159 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (prboKeyLength, prboMaxNumFiles, prboMaxFileSize, prboMaxFilesSize, prboMaxParmsSize, prboMaxHeaderLines, prboMaxHeaderLineLength))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #152 (line in Coconut source)
        _field_defaults = {"prboKeyLength": __new__.__defaults__[0], "prboMaxNumFiles": __new__.__defaults__[1], "prboMaxFileSize": __new__.__defaults__[2], "prboMaxFilesSize": __new__.__defaults__[3], "prboMaxParmsSize": __new__.__defaults__[4], "prboMaxHeaderLines": __new__.__defaults__[5], "prboMaxHeaderLineLength": __new__.__defaults__[6]}  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prboKeyLength', 'prboMaxNumFiles', 'prboMaxFileSize', 'prboMaxFilesSize', 'prboMaxParmsSize', 'prboMaxHeaderLines', 'prboMaxHeaderLineLength'))  #152 (line in Coconut source)

defaultParseRequestBodyOptions: ParseRequestBodyOptions = ParseRequestBodyOptions()  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)

#: noLimitParseRequestBodyOptions :: ParseRequestBodyOptions
noLimitParseRequestBodyOptions: ParseRequestBodyOptions = ParseRequestBodyOptions(  #173 (line in Coconut source)
    nothing, nothing, nothing, nothing, nothing, nothing, nothing)  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def setMaxRequestKeyLength(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #178 (line in Coconut source)
    """
    setMaxRequestKeyLength :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboKeyLength=Just(n))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestKeyLength)  #178 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def clearMaxRequestKeyLength(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #185 (line in Coconut source)
    """
    clearMaxRequestKeyLength :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboKeyLength=nothing)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestKeyLength)  #185 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def setMaxRequestNumFiles(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #192 (line in Coconut source)
    """
    setMaxRequestNumFiles :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxNumFiles=Just(n))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestNumFiles)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def clearMaxRequestNumFiles(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #199 (line in Coconut source)
    """
    clearMaxRequestNumFiles :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxNumFiles=nothing)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestNumFiles)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def setMaxRequestFileSize(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #206 (line in Coconut source)
    """
    setMaxRequestFileSize :: Int64 -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    -- of each file
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxFileSize=Just(n))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestFileSize)  #206 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def clearMaxRequestFileSize(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #214 (line in Coconut source)
    """
    clearMaxRequestFileSize :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxFileSize=nothing)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestFileSize)  #214 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def setMaxRequestFilesSize(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #221 (line in Coconut source)
    """
    setMaxRequestFilesSize :: Int64 -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    -- of all of the files together
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxFilesSize=Just(n))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestFilesSize)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def clearMaxRequestFilesSize(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #229 (line in Coconut source)
    """
    clearMaxRequestFilesSize :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxFilesSize=nothing)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestFilesSize)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def setMaxRequestParmsSize(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #236 (line in Coconut source)
    """
    setMaxRequestParmsSize :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    -- of everything that isn't a file
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxParmsSize=Just(n))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestParmsSize)  #236 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def clearMaxRequestParmsSize(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #244 (line in Coconut source)
    """
    clearMaxRequestParmsSize :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxParmsSize=nothing)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestParmsSize)  #244 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def setMaxHeaderLines(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #251 (line in Coconut source)
    """
    setMaxHeaderLines :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxHeaderLines=Just(n))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxHeaderLines)  #251 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def clearMaxHeaderLines(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #258 (line in Coconut source)
    """
    clearMaxHeaderLines :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxHeaderLines=nothing)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxHeaderLines)  #258 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def setMaxHeaderLineLength(n: int, options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #265 (line in Coconut source)
    """
    setMaxHeaderLineLength :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxHeaderLineLength=Just(n))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxHeaderLineLength)  #265 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def clearMaxHeaderLineLength(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #272 (line in Coconut source)
    """
    clearMaxHeaderLineLength :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxHeaderLineLength=nothing)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxHeaderLineLength)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def _limit(n: Maybe[int]) -> float:  #279 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(float("inf"), float, n)  #279 (line in Coconut source)


# Headers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #279 (line in Coconut source)


def parseContentType(s: bytes) -> (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]]):  #285 (line in Coconut source)
    """
    parseContentType :: ByteString -> (ByteString, [(ByteString, ByteString)])
    -- parseContentType(b"text/html; charset=utf-8") == (b"text/html", [(b"charset", b"utf-8")])
    """  #289 (line in Coconut source)
    message = _email.Message()  #290 (line in Coconut source)
# (which deals with what's in quotation marks)
    message["Content-Type"] = s.decode("latin-1").replace("\r", " ").replace("\n", " ")  # NOQA (how it's parsed)  #292 (line in Coconut source)
    found = message.get_params([], unquote=True) or [("", ""),]  #293 (line in Coconut source)
    return (  #294 (line in Coconut source)
        found[0][0].encode("latin-1"), [(name.encode("latin-1"), _param_value(value)) for name, value in found[1:]])  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseContentType)  #285 (line in Coconut source)


if TYPE_CHECKING:  #299 (line in Coconut source)
    @_coconut_tco  #299 (line in Coconut source)
    def _param_value(value: _coconut.typing.Union[str, (_coconut.typing.Tuple[str, str, str])]) -> bytes:  #299 (line in Coconut source)

        if _coconut.isinstance(value, str):  #301 (line in Coconut source)
            _coconut_case_value_0 = value  #301 (line in Coconut source)
            return _coconut_case_value_0.encode("latin-1")  #301 (line in Coconut source)
# (filename*=UTF-8''...)
        if _coconut.isinstance(value, _coconut.abc.Sequence) and not _coconut.isinstance(value, (_coconut.str, _coconut.bytes)) and _coconut.len(value) == 3:  #303 (line in Coconut source)
            _coconut_case_value_1 = value[2]  # pyright: ignore[reportGeneralTypeIssues]  #303 (line in Coconut source)
            return _coconut_case_value_1.encode("latin-1")  #303 (line in Coconut source)


        raise _coconut.NotImplementedError  #299 (line in Coconut source)
else:  #299 (line in Coconut source)
    @_coconut_tco  #299 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": '_coconut.typing.Union[str, (_coconut.typing.Tuple[str, str, str])]', "return": 'bytes'})  #300 (line in Coconut source)
    def _param_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #299 (line in Coconut source)
        if not _coconut_match_check_0:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #301 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #301 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_0  #301 (line in Coconut source)
                    if not _coconut_match_kwargs:  #301 (line in Coconut source)
                        _coconut_match_check_0 = True  #301 (line in Coconut source)
            if _coconut_match_check_0:  #301 (line in Coconut source)
                value = _coconut_match_set_name_value  #301 (line in Coconut source)

                return _coconut_tail_call_of(value.encode)("latin-1")  #301 (line in Coconut source)


        if not _coconut_match_check_0:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 1:  #303 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #303 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3):  #303 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_1[2]  #303 (line in Coconut source)
                    if not _coconut_match_kwargs:  #303 (line in Coconut source)
                        _coconut_match_check_0 = True  #303 (line in Coconut source)
            if _coconut_match_check_0:  #303 (line in Coconut source)
                value = _coconut_match_set_name_value  #303 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #303 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _param_value:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #303 (line in Coconut source)

                return _coconut_tail_call_of(value.encode)("latin-1")  #303 (line in Coconut source)



        if _coconut_match_check_0 is False:  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _param_value:', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)




def parseHttpAccept(s: bytes) -> _coconut.typing.Sequence[bytes]:  #306 (line in Coconut source)
    """
    parseHttpAccept :: ByteString -> [ByteString]
    -- the types in an Accept header, most wanted first (and most specific
    --  first, among those wanted as much)
    """  #311 (line in Coconut source)
    return (  #312 (line in Coconut source)
        (list)(  #316 (line in Coconut source)
        (map)(_coconut.operator.itemgetter((0)),  #315 (line in Coconut source)
        (sorted)(  #314 (line in Coconut source)
        _qualities(s)  #313 (line in Coconut source)
        , key=_preference))))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHttpAccept)  #306 (line in Coconut source)


def _qualities(s: bytes) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, int])]:  #320 (line in Coconut source)
    return [(value, maybe(1000, ident, quality)) for value, quality in parseQValueList(s)]  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_qualities)  #320 (line in Coconut source)


def _preference(item: (_coconut.typing.Tuple[bytes, int])) -> (_coconut.typing.Tuple[int, int]):  #324 (line in Coconut source)
    return (-item[1], item[0].count(b"*") - item[0].count(b";"))  #324 (line in Coconut source)


# Bodies:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_preference)  #324 (line in Coconut source)


class _coconut_union_RequestBodyType(_coconut.union_base):  #330 (line in Coconut source)
    """
    data RequestBodyType = UrlEncoded | Multipart ByteString
    -- the two ways that a form can be sent (the second has what separates its
    --  parts)
    """  #335 (line in Coconut source)
    __slots__ = ()  #330 (line in Coconut source)
    if TYPE_CHECKING:  #330 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UrlEncoded], _coconut.typing.Type[Multipart]], ...]]'  #330 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RequestBodyType]]'  #330 (line in Coconut source)
    else:  #330 (line in Coconut source)
        _coconut_union_variants = ('UrlEncoded', 'Multipart')  #330 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RequestBodyType'))(_coconut_union_RequestBodyType)  #330 (line in Coconut source)
class UrlEncoded(_coconut_union_RequestBodyType, _coconut.collections.namedtuple("UrlEncoded", ()), _coconut.union_variant):  #336 (line in Coconut source)
    __slots__ = ()  #336 (line in Coconut source)
    _coconut_is_data = True  #336 (line in Coconut source)
    __match_args__ = ()  #336 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #336 (line in Coconut source)
    def __eq__(self, other):  #336 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #336 (line in Coconut source)
    def __hash__(self):  #336 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #336 (line in Coconut source)
    if not TYPE_CHECKING:  #336 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #336 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #336 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #336 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #336 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #336 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #336 (line in Coconut source)

class Multipart(_coconut_union_RequestBodyType, _coconut.typing.NamedTuple("Multipart", [("boundary", 'bytes')]), _coconut.union_variant):  #337 (line in Coconut source)
    __slots__ = ()  #337 (line in Coconut source)
    _coconut_is_data = True  #337 (line in Coconut source)
    __match_args__ = ('boundary',)  #337 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #337 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #337 (line in Coconut source)
    def __eq__(self, other):  #337 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #337 (line in Coconut source)
    def __hash__(self):  #337 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #337 (line in Coconut source)
    if not TYPE_CHECKING:  #337 (line in Coconut source)
        boundary: bytes  #337 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #337 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #337 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #337 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #337 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #337 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (boundary,) = _coconut.data_field_getters(1)  #337 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #337 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('boundary',))  #337 (line in Coconut source)


if TYPE_CHECKING:  #330 (line in Coconut source)
    RequestBodyType = UrlEncoded | Multipart  #330 (line in Coconut source)
else:  #330 (line in Coconut source)
    _coconut_union_RequestBodyType.__union_variants__ = (UrlEncoded, Multipart)  #330 (line in Coconut source)
    _coconut_union_RequestBodyType.__union__ = _coconut_union_RequestBodyType  #330 (line in Coconut source)
    RequestBodyType = _coconut_union_RequestBodyType  #330 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def getRequestBodyType(req: Request) -> Maybe[RequestBodyType]:  #340 (line in Coconut source)
    """
    getRequestBodyType :: Request -> Maybe RequestBodyType
    """  #343 (line in Coconut source)
    content_type, attrs = parseContentType(maybe(b"", ident, lookup(hContentType, req.requestHeaders)))  #344 (line in Coconut source)
    _coconut_case_match_to_0 = content_type.lower()  #345 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #346 (line in Coconut source)
    if TYPE_CHECKING:  #346 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #346 (line in Coconut source)
    if _coconut_case_match_to_0 == b"application/x-www-form-urlencoded":  #346 (line in Coconut source)
        _coconut_case_match_check_0 = True  #346 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #346 (line in Coconut source)
        return _coconut_tail_call_of(Just)(UrlEncoded())  #347 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #348 (line in Coconut source)
        if TYPE_CHECKING:  #348 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #348 (line in Coconut source)
        if _coconut_case_match_to_0 == b"multipart/form-data":  #348 (line in Coconut source)
            _coconut_case_match_check_0 = True  #348 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #348 (line in Coconut source)
            return _coconut_tail_call_of(maybe)(nothing, _coconut_base_compose(Multipart, (Just, 0, False)), lookup(b"boundary", attrs))  #349 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #350 (line in Coconut source)
        return nothing  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestBodyType)  #340 (line in Coconut source)


_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #354 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def parseRequestBody(back_end: BackEnd[_coconut_typevar_C_3], req: Request) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[_coconut_typevar_C_3]]])]:  #354 (line in Coconut source)
    """
    parseRequestBody :: BackEnd y -> Request -> IO ([Param], [File y])
    -- a form's fields and files. ([], []) if it isn't a form.
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(parseRequestBodyEx)(defaultParseRequestBodyOptions, back_end, req)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequestBody)  #354 (line in Coconut source)


_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #362 (line in Coconut source)

@_coconut_tco  #362 (line in Coconut source)
def parseRequestBodyEx(options: ParseRequestBodyOptions, back_end: BackEnd[_coconut_typevar_C_4], req: Request) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[_coconut_typevar_C_4]]])]:  #362 (line in Coconut source)
    """
    parseRequestBodyEx :: ParseRequestBodyOptions -> BackEnd y -> Request -> IO ([Param], [File y])
    """  #365 (line in Coconut source)
    _coconut_case_match_to_1 = getRequestBodyType(req)  #366 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #367 (line in Coconut source)
    if TYPE_CHECKING:  #367 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #367 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #367 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #367 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #367 (line in Coconut source)
            _coconut_case_match_check_1 = True  #367 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #367 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(([], []))  #367 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #368 (line in Coconut source)
        if TYPE_CHECKING:  #368 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #368 (line in Coconut source)
            _coconut_match_set_name_body_type = _coconut_sentinel  #368 (line in Coconut source)
            body_type = _coconut_sentinel  #368 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #368 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #368 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #368 (line in Coconut source)
                _coconut_match_set_name_body_type = _coconut_match_temp_3[0]  #368 (line in Coconut source)
                _coconut_case_match_check_1 = True  #368 (line in Coconut source)
        if _coconut_case_match_check_1:  #368 (line in Coconut source)
            body_type = _coconut_match_set_name_body_type  #368 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #368 (line in Coconut source)
            return _coconut_tail_call_of(sinkRequestBodyEx)(options, back_end, body_type, getRequestBodyChunk(req))  #368 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #366 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #366 (line in Coconut source)
                _coconut.match_already_handled()  #366 (line in Coconut source)
            else:  #366 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #366 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #366 (line in Coconut source)

    raise _coconut_MatchError('match getRequestBodyType(req):', _coconut_case_match_to_1)  #366 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequestBodyEx)  #362 (line in Coconut source)


_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #371 (line in Coconut source)
def sinkRequestBody(back_end: BackEnd[_coconut_typevar_C_5], body_type: RequestBodyType, popper: IO[bytes]) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[_coconut_typevar_C_5]]])]:  #371 (line in Coconut source)
    """
    sinkRequestBody :: BackEnd y -> RequestBodyType -> IO ByteString -> IO ([Param], [File y])
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(sinkRequestBodyEx)(defaultParseRequestBodyOptions, back_end, body_type, popper)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkRequestBody)  #371 (line in Coconut source)


_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #378 (line in Coconut source)
def sinkRequestBodyEx(  #378 (line in Coconut source)
    options: ParseRequestBodyOptions, back_end: BackEnd[_coconut_typevar_C_6], body_type: RequestBodyType, popper: IO[bytes]  #379 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[_coconut_typevar_C_6]]])]:  #380 (line in Coconut source)
    """
    sinkRequestBodyEx ::
        ParseRequestBodyOptions -> BackEnd y -> RequestBodyType -> IO ByteString -> IO ([Param], [File y])
    """  #384 (line in Coconut source)
    _coconut_case_match_to_2 = body_type  #385 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #386 (line in Coconut source)
    if TYPE_CHECKING:  #386 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #386 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, UrlEncoded):  #386 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is UrlEncoded and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, UrlEncoded, 'UrlEncoded', 0)  #386 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #386 (line in Coconut source)
            _coconut_case_match_check_2 = True  #386 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #386 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (_url_encoded(options, popper), []))  #386 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #387 (line in Coconut source)
        if TYPE_CHECKING:  #387 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #387 (line in Coconut source)
            _coconut_match_set_name_boundary = _coconut_sentinel  #387 (line in Coconut source)
            boundary = _coconut_sentinel  #387 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Multipart):  #387 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Multipart and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Multipart, 'Multipart', 1)  #387 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #387 (line in Coconut source)
                _coconut_match_set_name_boundary = _coconut_match_temp_5[0]  #387 (line in Coconut source)
                _coconut_case_match_check_2 = True  #387 (line in Coconut source)
        if _coconut_case_match_check_2:  #387 (line in Coconut source)
            boundary = _coconut_match_set_name_boundary  #387 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #387 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: _Parts(options, back_end, boundary, popper).parse())  #387 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #385 (line in Coconut source)
        if TYPE_CHECKING:  #385 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #385 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, UrlEncoded) or _coconut.isinstance(_coconut_case_match_to_2, Multipart):  #385 (line in Coconut source)
                _coconut.match_already_handled()  #385 (line in Coconut source)
            else:  #385 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #385 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #385 (line in Coconut source)

    raise _coconut_MatchError('match body_type:', _coconut_case_match_to_2)  #385 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkRequestBodyEx)  #378 (line in Coconut source)


def _url_encoded(options: ParseRequestBodyOptions, popper: IO[bytes]) -> _coconut.typing.Sequence[Param]:  #390 (line in Coconut source)
    limit = _limit(options.prboMaxParmsSize)  #391 (line in Coconut source)
    body = b"".join(_up_to(limit, MaxParamSizeExceeded, _pieces(popper)))  #392 (line in Coconut source)
    return [((_coconut_comma_op))(_check_name(options, name), value) for name, value in parseSimpleQuery(body)]  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_url_encoded)  #390 (line in Coconut source)


def _up_to(limit: float, error: _coconut.typing.Callable[[T.Any], Exception], pieces: _coconut.typing.Iterable[bytes]) -> _coconut.typing.Iterable[bytes]:  #396 (line in Coconut source)
    """The pieces, unless there's more than limit."""  #397 (line in Coconut source)
    seen, checked = itertools.tee(pieces)  #398 (line in Coconut source)
    totals = (  #399 (line in Coconut source)
        (itertools.accumulate)(  #402 (line in Coconut source)
        (map)(len, seen)))  #401 (line in Coconut source)
    return map(lambda piece, total: piece if total <= limit else _raise(error(int(limit))), checked, totals)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_up_to)  #396 (line in Coconut source)


def _raise(exc: Exception) -> T.Any:  #407 (line in Coconut source)
    raise exc  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #407 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def _check_name(options: ParseRequestBodyOptions, name: bytes) -> bytes:  #411 (line in Coconut source)
    _coconut_where_limit_0 = _limit(options.prboKeyLength)  #413 (line in Coconut source)


    if len(name) <= _coconut_where_limit_0:  #412 (line in Coconut source)
        return name  #412 (line in Coconut source)
    return _coconut_tail_call_of(_raise)(ParamNameTooLong(name, int(_coconut_where_limit_0)))  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_name)  #411 (line in Coconut source)


class _Parts():  #416 (line in Coconut source)
    """
    A parser of a multipart body, which only has as much of it in memory as it
    needs to look for the next boundary in.
    """  #420 (line in Coconut source)
    __slots__ = ("options", "back_end", "delimiter", "pieces", "buffer", "sizes")  #421 (line in Coconut source)

    def __init__(self, options: ParseRequestBodyOptions, back_end: T.Any, boundary: bytes, popper: IO[bytes]) -> None:  #423 (line in Coconut source)
        self.options = options  # NOQA (a parser's state)  #424 (line in Coconut source)
        self.back_end = back_end  # NOQA (a parser's state)  #425 (line in Coconut source)
        self.delimiter = b"\r\n--" + boundary  # NOQA (a parser's state)  #426 (line in Coconut source)
        self.pieces = iter(_pieces(popper))  # NOQA (a parser's state)  #427 (line in Coconut source)
# (the first one doesn't need to have a line before it)
        self.buffer = bytearray(b"\r\n")  # NOQA (what's been read, but not used)  #429 (line in Coconut source)
        self.sizes = {"params": 0, "files": 0}  # NOQA (how much there's been)  #430 (line in Coconut source)


    def _more(self) -> bool:  #432 (line in Coconut source)
        """Read another piece, if there is one."""  #433 (line in Coconut source)
        piece = next(self.pieces, b"")  #434 (line in Coconut source)
        self.buffer.extend(piece)  #435 (line in Coconut source)
        return bool(piece)  #436 (line in Coconut source)


    def _take(self, n: int) -> bytes:  #438 (line in Coconut source)
        taken = bytes(self.buffer[:n])  #439 (line in Coconut source)
        del self.buffer[:n]  # NOQA (a parser's state)  #440 (line in Coconut source)
        return taken  #441 (line in Coconut source)


    def _until_delimiter(self) -> _coconut.typing.Iterable[bytes]:  #443 (line in Coconut source)
        """What comes before the next boundary, in pieces."""  #444 (line in Coconut source)

        def more() -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, T.Any])]:  #446 (line in Coconut source)
            at = self.buffer.find(self.delimiter)  #447 (line in Coconut source)
            if at == 0:  #448 (line in Coconut source)
                return None  #449 (line in Coconut source)
# (the end of what there is could be the start of a boundary)
            ready = at if at > 0 else len(self.buffer) - len(self.delimiter)  #451 (line in Coconut source)
            if ready > 0:  #452 (line in Coconut source)
                return (self._take(ready), ())  #453 (line in Coconut source)
            if not self._more():  #454 (line in Coconut source)
# (it ended without one)
                return (self._take(len(self.buffer)), ()) if self.buffer else None  #456 (line in Coconut source)
            return (b"", ())  #457 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(more, None, lambda: {"_coconut": lambda: _coconut, "bytes": lambda: bytes, "T": lambda: T})  #446 (line in Coconut source)


        return (filter)(bool, unfold(lambda _: more(), ()))  #459 (line in Coconut source)


    @_coconut_tco  #461 (line in Coconut source)
    def _line(self) -> _coconut.typing.Optional[bytes]:  #461 (line in Coconut source)
        """The next line, or None at the end."""  #462 (line in Coconut source)
        limit = _limit(self.options.prboMaxHeaderLineLength)  #463 (line in Coconut source)
        while b"\n" not in self.buffer:  #464 (line in Coconut source)
            if len(self.buffer) > limit:  #465 (line in Coconut source)
                raise HeaderLineTooLong(int(limit))  #466 (line in Coconut source)
            if not self._more():  #467 (line in Coconut source)
                return None  #468 (line in Coconut source)
        line = self._take(self.buffer.index(b"\n") + 1).rstrip(b"\r\n")  #469 (line in Coconut source)
        if len(line) <= limit:  #470 (line in Coconut source)
            return line  #470 (line in Coconut source)
        return _coconut_tail_call_of(_raise)(HeaderLineTooLong(int(limit)))  #470 (line in Coconut source)


    def _headers(self) -> _coconut.typing.Optional[T.Mapping[bytes, bytes]]:  #472 (line in Coconut source)
        """The header of a part, by its names in lowercase."""  #473 (line in Coconut source)
        limit = _limit(self.options.prboMaxHeaderLines)  #474 (line in Coconut source)
        lines = list((_up_to_lines)(limit, itertools.takewhile(bool, iter(self._line, None))))  #475 (line in Coconut source)
        return {name.strip().lower(): value.strip() for name, _colon, value in map(_coconut.operator.methodcaller("partition", b":"), lines)} or None  #476 (line in Coconut source)


    def _counting(self, kind: str, own: float, total: float, error: _coconut.typing.Callable[[T.Any], Exception], pieces: _coconut.typing.Iterable[bytes]) -> _coconut.typing.Iterable[bytes]:  #478 (line in Coconut source)
        """The pieces, unless they're more than own, or make more than total of their kind."""  #479 (line in Coconut source)
        left = total - self.sizes[kind]  #480 (line in Coconut source)
        limit = min(own, left)  #481 (line in Coconut source)

        def counted(piece: bytes) -> bytes:  #483 (line in Coconut source)
            self.sizes[kind] += len(piece)  # NOQA (a parser's state)  #484 (line in Coconut source)
            return piece  #485 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted, None, lambda: {"bytes": lambda: bytes})  #483 (line in Coconut source)


        return map(counted, _up_to(limit, lambda _: error(int(own if own <= left else total)), pieces))  #487 (line in Coconut source)


    def parse(self) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[T.Any]]]):  #489 (line in Coconut source)
# (whatever's before the first boundary is ignored)
        consume(self._until_delimiter())  #491 (line in Coconut source)
        parts = list(unfold(lambda _: self._part(), ()))  #492 (line in Coconut source)
        return (  #493 (line in Coconut source)
            [value for is_file, value in parts if is_file is False],  #494 (line in Coconut source)
            [value for is_file, value in parts if is_file is True])  #495 (line in Coconut source)


    def _part(self) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut.typing.Optional[bool], T.Any]), T.Any])]:  #498 (line in Coconut source)
        """The next part, as whether it's a file and what it is, or None after the last one."""  #499 (line in Coconut source)
        self._take(len(self.delimiter))  #500 (line in Coconut source)
        after = self._line()  #501 (line in Coconut source)
        if after is None or after.startswith(b"--"):  #502 (line in Coconut source)
# (whatever's after the last one is ignored too, but it has to be read)
            self.buffer.clear()  #504 (line in Coconut source)
            consume(self.pieces)  #505 (line in Coconut source)
            return None  #506 (line in Coconut source)
        headers = self._headers()  #507 (line in Coconut source)
        found = self._found(({} if headers is None else headers), self._until_delimiter())  #508 (line in Coconut source)
        return (found, ())  #509 (line in Coconut source)


    def _found(self, headers: T.Mapping[bytes, bytes], pieces: _coconut.typing.Iterable[bytes]) -> (_coconut.typing.Tuple[_coconut.typing.Optional[bool], T.Any]):  #511 (line in Coconut source)
        options = self.options  #512 (line in Coconut source)
        attrs = parseContentType(headers.get(b"content-disposition", b""))[1]  #513 (line in Coconut source)
        found = lookup(b"name", attrs)  #514 (line in Coconut source)
# (one without a name is ignored)
        if (isinstance)(found, Nothing):  #516 (line in Coconut source)
            consume(pieces)  #517 (line in Coconut source)
            return (None, None)  #518 (line in Coconut source)
        name = _check_name(options, found.x)  #519 (line in Coconut source)
        _coconut_case_match_to_3 = lookup(b"filename", attrs)  #520 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #521 (line in Coconut source)
        if TYPE_CHECKING:  #521 (line in Coconut source)
            _coconut_match_set_name_file_name = _coconut_sentinel  #521 (line in Coconut source)
            file_name = _coconut_sentinel  #521 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Just):  #521 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #521 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #521 (line in Coconut source)
                _coconut_match_set_name_file_name = _coconut_match_temp_6[0]  #521 (line in Coconut source)
                _coconut_case_match_check_3 = True  #521 (line in Coconut source)
        if _coconut_case_match_check_3:  #521 (line in Coconut source)
            file_name = _coconut_match_set_name_file_name  #521 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #521 (line in Coconut source)
            return (  #522 (line in Coconut source)
                True,  #523 (line in Coconut source)
                self._file(name, file_name, headers.get(b"content-type", b"application/octet-stream"), pieces))  #524 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #526 (line in Coconut source)
            limit = _limit(options.prboMaxParmsSize)  #527 (line in Coconut source)
            return (False, (name, b"".join(self._counting("params", limit, limit, MaxParamSizeExceeded, pieces))))  #528 (line in Coconut source)


    def _file(self, name: bytes, file_name: bytes, content_type: bytes, pieces: _coconut.typing.Iterable[bytes]) -> File[T.Any]:  #530 (line in Coconut source)
        options = self.options  #531 (line in Coconut source)
        limit = _limit(options.prboMaxNumFiles)  #532 (line in Coconut source)
        self.sizes["number"] = self.sizes.get("number", 0) + 1  # NOQA (a parser's state)  #533 (line in Coconut source)
        if self.sizes["number"] > limit:  #534 (line in Coconut source)
            raise MaxFileNumberExceeded(int(limit))  #535 (line in Coconut source)
        counted = iter(self._counting(  #536 (line in Coconut source)
            "files", _limit(options.prboMaxFileSize), _limit(options.prboMaxFilesSize), MaxFileSizeExceeded, pieces))  #537 (line in Coconut source)
        contents = unIO(self.back_end(name, FileInfo(file_name, content_type, ()), IO(lambda: next(counted, b""))))  #539 (line in Coconut source)
# (it might not have wanted all of it)
        consume(counted)  #541 (line in Coconut source)
        return (name, FileInfo(file_name, content_type, contents))  #542 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #542 (line in Coconut source)

def _up_to_lines(limit: float, lines: _coconut.typing.Iterable[bytes]) -> _coconut.typing.Iterable[bytes]:  #545 (line in Coconut source)
    return map(lambda i, line: line if i < limit else _raise(TooManyHeaderLines(int(limit))), count(), lines)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_up_to_lines)  #545 (line in Coconut source)


__all__ = [  #549 (line in Coconut source)
    "FileInfo",  #550 (line in Coconut source)
    "lbsBackEnd",  #551 (line in Coconut source)
    "tempFileBackEnd",  #552 (line in Coconut source)
    "tempFileBackEndOpts",  #553 (line in Coconut source)
    "RequestParseException",  #554 (line in Coconut source)
    "MaxParamSizeExceeded",  #555 (line in Coconut source)
    "ParamNameTooLong",  #556 (line in Coconut source)
    "MaxFileNumberExceeded",  #557 (line in Coconut source)
    "MaxFileSizeExceeded",  #558 (line in Coconut source)
    "TooManyHeaderLines",  #559 (line in Coconut source)
    "HeaderLineTooLong",  #560 (line in Coconut source)
    "ParseRequestBodyOptions",  #561 (line in Coconut source)
    "defaultParseRequestBodyOptions",  #562 (line in Coconut source)
    "noLimitParseRequestBodyOptions",  #563 (line in Coconut source)
    "setMaxRequestKeyLength",  #564 (line in Coconut source)
    "clearMaxRequestKeyLength",  #565 (line in Coconut source)
    "setMaxRequestNumFiles",  #566 (line in Coconut source)
    "clearMaxRequestNumFiles",  #567 (line in Coconut source)
    "setMaxRequestFileSize",  #568 (line in Coconut source)
    "clearMaxRequestFileSize",  #569 (line in Coconut source)
    "setMaxRequestFilesSize",  #570 (line in Coconut source)
    "clearMaxRequestFilesSize",  #571 (line in Coconut source)
    "setMaxRequestParmsSize",  #572 (line in Coconut source)
    "clearMaxRequestParmsSize",  #573 (line in Coconut source)
    "setMaxHeaderLines",  #574 (line in Coconut source)
    "clearMaxHeaderLines",  #575 (line in Coconut source)
    "setMaxHeaderLineLength",  #576 (line in Coconut source)
    "clearMaxHeaderLineLength",  #577 (line in Coconut source)
    "parseContentType",  #578 (line in Coconut source)
    "parseHttpAccept",  #579 (line in Coconut source)
    "RequestBodyType",  #580 (line in Coconut source)
    "getRequestBodyType",  #581 (line in Coconut source)
    "parseRequestBody",  #582 (line in Coconut source)
    "parseRequestBodyEx",  #583 (line in Coconut source)
    "sinkRequestBody",  #584 (line in Coconut source)
    "sinkRequestBodyEx",  #585 (line in Coconut source)
    "Param",  #586 (line in Coconut source)
    "File",  #587 (line in Coconut source)
    "BackEnd",  #588 (line in Coconut source)
    "UrlEncoded",  #589 (line in Coconut source)
    "Multipart"]  #590 (line in Coconut source)
