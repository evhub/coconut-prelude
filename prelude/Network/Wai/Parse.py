#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x47ab1f84

# Compiled with Coconut version 3.4.0-post_dev140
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
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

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
from prelude.Data.List import lookup  #26 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #27 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseSimpleQuery  #28 (line in Coconut source)
from prelude.Network.Wai import Request  #29 (line in Coconut source)
from prelude.Network.Wai import getRequestBodyChunk  #29 (line in Coconut source)
from prelude.Network.Wai.Header import parseQValueList  #30 (line in Coconut source)


#: type Param = (ByteString, ByteString)
if TYPE_CHECKING:  #34 (line in Coconut source)
    Param = _coconut.TypeAliasType("Param", '(_coconut.typing.Tuple[bytes, bytes])')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    Param = _coconut_type_alias('Param', '(_coconut.typing.Tuple[bytes, bytes])', _coconut.globals())  #34 (line in Coconut source)



_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_FileInfo(_coconut.typing.Tuple['bytes', 'bytes', '_coconut_typevar_C_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0]):  #37 (line in Coconut source)
        __match_args__ = ('fileName', 'fileContentType', 'fileContent')  #37 (line in Coconut source)
        def __new__(cls, fileName: 'bytes', fileContentType: 'bytes', fileContent: '_coconut_typevar_C_0'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def fileName(self) -> 'bytes':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def fileContentType(self) -> 'bytes':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def fileContent(self) -> '_coconut_typevar_C_0':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_FileInfo(_coconut.NamedTuple("FileInfo", [("fileName", 'bytes'), ("fileContentType", 'bytes'), ("fileContent", '_coconut_typevar_C_0')]), _coconut.typing.Generic[_coconut_typevar_C_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class FileInfo(_coconut_data_fields_FileInfo[_coconut_typevar_C_0], _coconut.typing.Generic[_coconut_typevar_C_0]):  #37 (line in Coconut source)
    """
    data FileInfo c = FileInfo {fileName :: ByteString, fileContentType :: ByteString, fileContent :: c}
    -- (whoever sent it chose its name: don't use it as a path)
    """  #41 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('fileName', 'fileContentType', 'fileContent')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        fileName: bytes  #37 (line in Coconut source)
        fileContentType: bytes  #37 (line in Coconut source)
        fileContent: _coconut_typevar_C_0  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fileName, fileContentType, fileContent,) = _coconut.data_field_getters(3)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    __record_syntax__ = True  #42 (line in Coconut source)


    #: type File y = (ByteString, FileInfo y)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fileName', 'fileContentType', 'fileContent'))  #42 (line in Coconut source)

_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    File = _coconut.TypeAliasType("File", '(_coconut.typing.Tuple[bytes, FileInfo[_coconut_typevar_C_1]])', type_params=(_coconut_typevar_C_1,))  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    File = _coconut_type_alias('File', '(_coconut.typing.Tuple[bytes, FileInfo[_coconut_typevar_C_1]])', _coconut.globals(), None, None, (_coconut_typevar_C_1,))  #46 (line in Coconut source)

#: type BackEnd a = ByteString -> FileInfo () -> IO ByteString -> IO a
#: -- what to do with a file: given the field's name, about the file, and how
#: --  to get its next piece (b"" at the end)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    BackEnd = _coconut.TypeAliasType("BackEnd", '_coconut.typing.Callable[[bytes, FileInfo[Unit], IO[bytes]], IO[_coconut_typevar_C_2]]', type_params=(_coconut_typevar_C_2,))  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    BackEnd = _coconut_type_alias('BackEnd', '_coconut.typing.Callable[[bytes, FileInfo[Unit], IO[bytes]], IO[_coconut_typevar_C_2]]', _coconut.globals(), None, None, (_coconut_typevar_C_2,))  #50 (line in Coconut source)



def _pieces(popper: IO[bytes]) -> _coconut.typing.Iterable[bytes]:  #53 (line in Coconut source)
    return iter(lambda: unIO(popper), b"")  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #53 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def lbsBackEnd(_name: bytes, _info: FileInfo[Unit], popper: IO[bytes]) -> IO[bytes]:  #56 (line in Coconut source)
    """
    lbsBackEnd :: Monad m => ignored1 -> ignored2 -> m ByteString -> m ByteString
    -- keeps files in memory
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: b"".join(_pieces(popper)))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lbsBackEnd)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def tempFileBackEnd(  #64 (line in Coconut source)
    state: InternalState,  #65 (line in Coconut source)
    _name: bytes,  #66 (line in Coconut source)
    _info: FileInfo[Unit],  #67 (line in Coconut source)
    popper: IO[bytes]  #68 (line in Coconut source)
    ) -> IO[str]:  #69 (line in Coconut source)
    """
    tempFileBackEnd :: InternalState -> ignored1 -> ignored2 -> IO ByteString -> IO FilePath
    -- saves files as temporary ones, which are deleted at the end of the
    --  ResourceT that the state is from
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(tempFileBackEndOpts)(  #75 (line in Coconut source)
        IO(_tempfile.gettempdir), "webenc.buf", state, _name, _info, popper)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tempFileBackEnd)  #64 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def tempFileBackEndOpts(  #80 (line in Coconut source)
    get_dir: IO[str],  #81 (line in Coconut source)
    pattern: str,  #82 (line in Coconut source)
    state: InternalState,  #83 (line in Coconut source)
    _name: bytes,  #84 (line in Coconut source)
    _info: FileInfo[Unit],  #85 (line in Coconut source)
    popper: IO[bytes]  #86 (line in Coconut source)
    ) -> IO[str]:  #87 (line in Coconut source)
    """
    tempFileBackEndOpts ::
        IO FilePath -> String -> InternalState -> ignored1 -> ignored2 -> IO ByteString -> IO FilePath
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _save(unIO(get_dir), pattern, state, popper))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tempFileBackEndOpts)  #80 (line in Coconut source)


def _save(directory: str, pattern: str, state: InternalState, popper: IO[bytes]) -> str:  #95 (line in Coconut source)
    fd, path = _tempfile.mkstemp(pattern, dir=directory)  #96 (line in Coconut source)
    # (first, in case something goes wrong before the end)
    unIO(runInternalState(register(IO(lambda: _remove(path))), state))  #98 (line in Coconut source)
    with _os.fdopen(fd, "wb") as f:  #99 (line in Coconut source)
        (  #100 (line in Coconut source)
            (consume)(  #103 (line in Coconut source)
            (map)(f.write,  #102 (line in Coconut source)
            _pieces(popper))))  #101 (line in Coconut source)
    return path  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_save)  #95 (line in Coconut source)


def _remove(path: str) -> Unit:  #108 (line in Coconut source)
    try:  #109 (line in Coconut source)
        _os.remove(path)  #110 (line in Coconut source)
    except FileNotFoundError:  #111 (line in Coconut source)
        pass  #112 (line in Coconut source)
    return ()  #113 (line in Coconut source)


# How much to accept:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove)  #108 (line in Coconut source)


class RequestParseException(Exception):  #119 (line in Coconut source)
    """
    data RequestParseException
        = MaxParamSizeExceeded Int
        | ParamNameTooLong ByteString Int
        | MaxFileNumberExceeded Int
        | FilenameTooLong ByteString Int
        | TooManyHeaderLines Int
        | ...
    -- each of which is a subclass
    """  #129 (line in Coconut source)


class MaxParamSizeExceeded(RequestParseException):  #132 (line in Coconut source)
    """MaxParamSizeExceeded :: Int -> RequestParseException"""  #133 (line in Coconut source)

    def __str__(self) -> str:  #135 (line in Coconut source)
        return f"maximum parameter size exceeded: {self.args[0]}"  #135 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #135 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #135 (line in Coconut source)

class ParamNameTooLong(RequestParseException):  #138 (line in Coconut source)
    """ParamNameTooLong :: ByteString -> Int -> RequestParseException"""  #139 (line in Coconut source)

    def __str__(  #141 (line in Coconut source)
        self  #142 (line in Coconut source)
        ) -> str:  #143 (line in Coconut source)
        return f"parameter name {self.args[0][:64]!r} is too long: the maximum is {self.args[1]}"  #143 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #141 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #141 (line in Coconut source)

class MaxFileNumberExceeded(RequestParseException):  #146 (line in Coconut source)
    """MaxFileNumberExceeded :: Int -> RequestParseException"""  #147 (line in Coconut source)

    def __str__(self) -> str:  #149 (line in Coconut source)
        return f"maximum number of files exceeded: {self.args[0]}"  #149 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #149 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #149 (line in Coconut source)

class MaxFileSizeExceeded(RequestParseException):  #152 (line in Coconut source)
    """MaxFileSizeExceeded :: Int -> RequestParseException"""  #153 (line in Coconut source)

    def __str__(self) -> str:  #155 (line in Coconut source)
        return f"maximum size of files exceeded: {self.args[0]}"  #155 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #155 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #155 (line in Coconut source)

class TooManyHeaderLines(RequestParseException):  #158 (line in Coconut source)
    """TooManyHeaderLines :: Int -> RequestParseException"""  #159 (line in Coconut source)

    def __str__(self) -> str:  #161 (line in Coconut source)
        return (f"too many lines in the header of a part: the maximum is {self.args[0]}")  #162 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #161 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #161 (line in Coconut source)

class HeaderLineTooLong(RequestParseException):  #166 (line in Coconut source)
    """HeaderLineTooLong :: Int -> RequestParseException"""  #167 (line in Coconut source)

    def __str__(self) -> str:  #169 (line in Coconut source)
        return (f"a line in the header of a part is too long: the maximum is {self.args[0]}")  #170 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #169 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #169 (line in Coconut source)

class ParseRequestBodyOptions(_coconut.NamedTuple("ParseRequestBodyOptions", [("prboKeyLength", 'Maybe[int]'), ("prboMaxNumFiles", 'Maybe[int]'), ("prboMaxFileSize", 'Maybe[int]'), ("prboMaxFilesSize", 'Maybe[int]'), ("prboMaxParmsSize", 'Maybe[int]'), ("prboMaxHeaderLines", 'Maybe[int]'), ("prboMaxHeaderLineLength", 'Maybe[int]')])):  #174 (line in Coconut source)
    """
    data ParseRequestBodyOptions
    -- see defaultParseRequestBodyOptions, and the functions that change it
    """  #186 (line in Coconut source)


    #: defaultParseRequestBodyOptions :: ParseRequestBodyOptions
    #: -- names of up to 32 bytes, 10 files of any size, 64 KB or so of
    #: --  everything else, and headers of up to 32 lines of 8190 bytes
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('prboKeyLength', 'prboMaxNumFiles', 'prboMaxFileSize', 'prboMaxFilesSize', 'prboMaxParmsSize', 'prboMaxHeaderLines', 'prboMaxHeaderLineLength')  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        prboKeyLength: Maybe[int]  #174 (line in Coconut source)
        prboMaxNumFiles: Maybe[int]  #174 (line in Coconut source)
        prboMaxFileSize: Maybe[int]  #174 (line in Coconut source)
        prboMaxFilesSize: Maybe[int]  #174 (line in Coconut source)
        prboMaxParmsSize: Maybe[int]  #174 (line in Coconut source)
        prboMaxHeaderLines: Maybe[int]  #174 (line in Coconut source)
        prboMaxHeaderLineLength: Maybe[int]  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prboKeyLength, prboMaxNumFiles, prboMaxFileSize, prboMaxFilesSize, prboMaxParmsSize, prboMaxHeaderLines, prboMaxHeaderLineLength,) = _coconut.data_field_getters(7)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    def __new__(cls,  #174 (line in Coconut source)
        prboKeyLength: Maybe[int]=Just(32),  #175 (line in Coconut source)
        prboMaxNumFiles: Maybe[int]=Just(10),  #176 (line in Coconut source)
        prboMaxFileSize: Maybe[int]=nothing,  #177 (line in Coconut source)
        prboMaxFilesSize: Maybe[int]=nothing,  #178 (line in Coconut source)
        prboMaxParmsSize: Maybe[int]=Just(65336),  #179 (line in Coconut source)
        prboMaxHeaderLines: Maybe[int]=Just(32),  #180 (line in Coconut source)
        prboMaxHeaderLineLength: Maybe[int]=Just(8190)):  #181 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (prboKeyLength, prboMaxNumFiles, prboMaxFileSize, prboMaxFilesSize, prboMaxParmsSize, prboMaxHeaderLines, prboMaxHeaderLineLength))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #174 (line in Coconut source)
        _field_defaults = {"prboKeyLength": __new__.__defaults__[0], "prboMaxNumFiles": __new__.__defaults__[1], "prboMaxFileSize": __new__.__defaults__[2], "prboMaxFilesSize": __new__.__defaults__[3], "prboMaxParmsSize": __new__.__defaults__[4], "prboMaxHeaderLines": __new__.__defaults__[5], "prboMaxHeaderLineLength": __new__.__defaults__[6]}  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prboKeyLength', 'prboMaxNumFiles', 'prboMaxFileSize', 'prboMaxFilesSize', 'prboMaxParmsSize', 'prboMaxHeaderLines', 'prboMaxHeaderLineLength'))  #174 (line in Coconut source)

defaultParseRequestBodyOptions: ParseRequestBodyOptions = ParseRequestBodyOptions()  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)

#: noLimitParseRequestBodyOptions :: ParseRequestBodyOptions
noLimitParseRequestBodyOptions: ParseRequestBodyOptions = ParseRequestBodyOptions(  #195 (line in Coconut source)
    nothing, nothing, nothing, nothing, nothing, nothing, nothing)  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def setMaxRequestKeyLength(  #200 (line in Coconut source)
    n: int,  #201 (line in Coconut source)
    options: ParseRequestBodyOptions  #202 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #203 (line in Coconut source)
    """
    setMaxRequestKeyLength :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboKeyLength=Just(n))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestKeyLength)  #200 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def clearMaxRequestKeyLength(  #210 (line in Coconut source)
    options: ParseRequestBodyOptions  #211 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #212 (line in Coconut source)
    """
    clearMaxRequestKeyLength :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboKeyLength=nothing)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestKeyLength)  #210 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def setMaxRequestNumFiles(  #219 (line in Coconut source)
    n: int,  #220 (line in Coconut source)
    options: ParseRequestBodyOptions  #221 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #222 (line in Coconut source)
    """
    setMaxRequestNumFiles :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxNumFiles=Just(n))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestNumFiles)  #219 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def clearMaxRequestNumFiles(  #229 (line in Coconut source)
    options: ParseRequestBodyOptions  #230 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #231 (line in Coconut source)
    """
    clearMaxRequestNumFiles :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxNumFiles=nothing)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestNumFiles)  #229 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def setMaxRequestFileSize(  #238 (line in Coconut source)
    n: int,  #239 (line in Coconut source)
    options: ParseRequestBodyOptions  #240 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #241 (line in Coconut source)
    """
    setMaxRequestFileSize :: Int64 -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    -- of each file
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxFileSize=Just(n))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestFileSize)  #238 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def clearMaxRequestFileSize(  #249 (line in Coconut source)
    options: ParseRequestBodyOptions  #250 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #251 (line in Coconut source)
    """
    clearMaxRequestFileSize :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxFileSize=nothing)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestFileSize)  #249 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def setMaxRequestFilesSize(  #258 (line in Coconut source)
    n: int,  #259 (line in Coconut source)
    options: ParseRequestBodyOptions  #260 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #261 (line in Coconut source)
    """
    setMaxRequestFilesSize :: Int64 -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    -- of all of the files together
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxFilesSize=Just(n))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestFilesSize)  #258 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def clearMaxRequestFilesSize(  #269 (line in Coconut source)
    options: ParseRequestBodyOptions  #270 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #271 (line in Coconut source)
    """
    clearMaxRequestFilesSize :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxFilesSize=nothing)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestFilesSize)  #269 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def setMaxRequestParmsSize(  #278 (line in Coconut source)
    n: int,  #279 (line in Coconut source)
    options: ParseRequestBodyOptions  #280 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #281 (line in Coconut source)
    """
    setMaxRequestParmsSize :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    -- of everything that isn't a file
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxParmsSize=Just(n))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxRequestParmsSize)  #278 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def clearMaxRequestParmsSize(  #289 (line in Coconut source)
    options: ParseRequestBodyOptions  #290 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #291 (line in Coconut source)
    """
    clearMaxRequestParmsSize :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxParmsSize=nothing)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxRequestParmsSize)  #289 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def setMaxHeaderLines(  #298 (line in Coconut source)
    n: int,  #299 (line in Coconut source)
    options: ParseRequestBodyOptions  #300 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #301 (line in Coconut source)
    """
    setMaxHeaderLines :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxHeaderLines=Just(n))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxHeaderLines)  #298 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def clearMaxHeaderLines(options: ParseRequestBodyOptions) -> ParseRequestBodyOptions:  #308 (line in Coconut source)
    """
    clearMaxHeaderLines :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxHeaderLines=nothing)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxHeaderLines)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def setMaxHeaderLineLength(  #315 (line in Coconut source)
    n: int,  #316 (line in Coconut source)
    options: ParseRequestBodyOptions  #317 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #318 (line in Coconut source)
    """
    setMaxHeaderLineLength :: Int -> ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxHeaderLineLength=Just(n))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxHeaderLineLength)  #315 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def clearMaxHeaderLineLength(  #325 (line in Coconut source)
    options: ParseRequestBodyOptions  #326 (line in Coconut source)
    ) -> ParseRequestBodyOptions:  #327 (line in Coconut source)
    """
    clearMaxHeaderLineLength :: ParseRequestBodyOptions -> ParseRequestBodyOptions
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(prboMaxHeaderLineLength=nothing)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearMaxHeaderLineLength)  #325 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def _limit(n: Maybe[int]) -> float:  #334 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(float("inf"), float, n)  #334 (line in Coconut source)


# Headers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #334 (line in Coconut source)


def parseContentType(s: bytes) -> (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, bytes])]]):  #340 (line in Coconut source)
    """
    parseContentType :: ByteString -> (ByteString, [(ByteString, ByteString)])
    -- parseContentType(b"text/html; charset=utf-8") == (b"text/html", [(b"charset", b"utf-8")])
    """  #344 (line in Coconut source)
    message = _email.Message()  #345 (line in Coconut source)
    # (which deals with what's in quotation marks)
    message["Content-Type"] = s.decode("latin-1").replace("\r", " ").replace("\n", " ")  # NOQA (how it's parsed)  #347 (line in Coconut source)
    found = message.get_params([], unquote=True) or [("", ""),]  #348 (line in Coconut source)
    return (  #349 (line in Coconut source)
        found[0][0].encode("latin-1"),  #350 (line in Coconut source)
        [(name.encode("latin-1"), _param_value(value)) for name, value in found[1:]])  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseContentType)  #340 (line in Coconut source)


if TYPE_CHECKING:  #355 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    def _param_value(value: _coconut.typing.Union[str, (_coconut.typing.Tuple[str, str, str])]) -> bytes:  #355 (line in Coconut source)

        if _coconut.isinstance(value, str):  #357 (line in Coconut source)
            _coconut_case_value_0 = value  #357 (line in Coconut source)
            return _coconut_case_value_0.encode("latin-1")  #357 (line in Coconut source)
        # (filename*=UTF-8''...)
        _coconut.must_not_be_text(_coconut.matched_text((value,)))  #359 (line in Coconut source)
        if _coconut.isinstance(value, _coconut.abc.Sequence) and not _coconut.isinstance(value, (_coconut.str, _coconut.bytes)) and _coconut.len(value) == 3:  #359 (line in Coconut source)
            _coconut_case_value_1 = value[2]  # pyright: ignore[reportGeneralTypeIssues]  #359 (line in Coconut source)
            return _coconut_case_value_1.encode("latin-1")  #359 (line in Coconut source)


        raise _coconut.NotImplementedError  #355 (line in Coconut source)
else:  #355 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": '_coconut.typing.Union[str, (_coconut.typing.Tuple[str, str, str])]', "return": 'bytes'})  #355 (line in Coconut source)
    def _param_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #355 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #355 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #355 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #355 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #355 (line in Coconut source)
        if not _coconut_match_check_0:  #357 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #357 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #357 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #357 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, str):  #357 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_0  #357 (line in Coconut source)
                    if not _coconut_match_kwargs:  #357 (line in Coconut source)
                        _coconut_match_check_0 = True  #357 (line in Coconut source)
            if _coconut_match_check_0:  #357 (line in Coconut source)
                value = _coconut_match_set_name_value  #357 (line in Coconut source)

                return _coconut_tail_call_of(value.encode)("latin-1")  #357 (line in Coconut source)


        if not _coconut_match_check_0:  #359 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #359 (line in Coconut source)
            if _coconut_match_args_len == 1:  #359 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #359 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3):  #359 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_1[2]  #359 (line in Coconut source)
                    if not _coconut_match_kwargs:  #359 (line in Coconut source)
                        _coconut_match_check_0 = True  #359 (line in Coconut source)
            if _coconut_match_check_0:  #359 (line in Coconut source)
                value = _coconut_match_set_name_value  #359 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #359 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, _, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #359 (line in Coconut source)

                return _coconut_tail_call_of(value.encode)("latin-1")  #359 (line in Coconut source)



        if _coconut_match_check_0 is False:  #355 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _param_value', _coconut_match_args, _coconut_match_kwargs)  #355 (line in Coconut source)




def parseHttpAccept(s: bytes) -> _coconut.typing.Sequence[bytes]:  #362 (line in Coconut source)
    """
    parseHttpAccept :: ByteString -> [ByteString]
    -- the types in an Accept header, most wanted first (and most specific
    --  first, among those wanted as much)
    """  #367 (line in Coconut source)
    return (  #368 (line in Coconut source)
        [_coconut_obj[0] for _coconut_obj in  #371 (line in Coconut source)
        (sorted)(  #370 (line in Coconut source)
        _qualities(s)  #369 (line in Coconut source)
        , key=_preference)])  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHttpAccept)  #362 (line in Coconut source)


def _qualities(s: bytes) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, int])]:  #376 (line in Coconut source)
    return [(value, maybe(1000, ident, quality)) for value, quality in parseQValueList(s)]  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_qualities)  #376 (line in Coconut source)


def _preference(item: (_coconut.typing.Tuple[bytes, int])) -> (_coconut.typing.Tuple[int, int]):  #380 (line in Coconut source)
    return (-item[1], item[0].count(b"*") - item[0].count(b";"))  #381 (line in Coconut source)


# Bodies:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_preference)  #380 (line in Coconut source)


class _coconut_union_RequestBodyType(_coconut.union_base):  #388 (line in Coconut source)
    """
    data RequestBodyType = UrlEncoded | Multipart ByteString
    -- the two ways that a form can be sent (the second has what separates its
    --  parts)
    """  #393 (line in Coconut source)
    __slots__ = ()  #388 (line in Coconut source)
    if TYPE_CHECKING:  #388 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UrlEncoded], _coconut.typing.Type[Multipart]], ...]]'  #388 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RequestBodyType]]'  #388 (line in Coconut source)
    else:  #388 (line in Coconut source)
        _coconut_union_variants = ('UrlEncoded', 'Multipart')  #388 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RequestBodyType = _coconut.class_named(_coconut_py_str('RequestBodyType'))(_coconut_union_RequestBodyType)  #388 (line in Coconut source)
class UrlEncoded(_coconut_union_RequestBodyType, _coconut.collections.namedtuple("UrlEncoded", ()), _coconut.union_variant):  #394 (line in Coconut source)
    __slots__ = ()  #394 (line in Coconut source)
    _coconut_is_data = True  #394 (line in Coconut source)
    __match_args__ = ()  #394 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #394 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #394 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #394 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #394 (line in Coconut source)
    def __eq__(self, other):  #394 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #394 (line in Coconut source)
    def __hash__(self):  #394 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #394 (line in Coconut source)
    if not TYPE_CHECKING:  #394 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #394 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #394 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #394 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #394 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #394 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #394 (line in Coconut source)

class Multipart(_coconut_union_RequestBodyType, _coconut.NamedTuple("Multipart", [("boundary", 'bytes')]), _coconut.union_variant):  #395 (line in Coconut source)
    __slots__ = ()  #395 (line in Coconut source)
    _coconut_is_data = True  #395 (line in Coconut source)
    __match_args__ = ('boundary',)  #395 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #395 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #395 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #395 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #395 (line in Coconut source)
    def __eq__(self, other):  #395 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #395 (line in Coconut source)
    def __hash__(self):  #395 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #395 (line in Coconut source)
    if not TYPE_CHECKING:  #395 (line in Coconut source)
        boundary: bytes  #395 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #395 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #395 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #395 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #395 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #395 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (boundary,) = _coconut.data_field_getters(1)  #395 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #395 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('boundary',))  #395 (line in Coconut source)


if TYPE_CHECKING:  #388 (line in Coconut source)
    RequestBodyType: _coconut.typing.TypeAlias = UrlEncoded | Multipart  #388 (line in Coconut source)
else:  #388 (line in Coconut source)
    _coconut_union_RequestBodyType.__union_variants__ = (UrlEncoded, Multipart)  #388 (line in Coconut source)
    _coconut_union_RequestBodyType.__union__ = _coconut_union_RequestBodyType  #388 (line in Coconut source)
    RequestBodyType = _coconut_union_RequestBodyType  #388 (line in Coconut source)

@_coconut_tco  #398 (line in Coconut source)
def getRequestBodyType(req: Request) -> Maybe[RequestBodyType]:  #398 (line in Coconut source)
    """
    getRequestBodyType :: Request -> Maybe RequestBodyType
    """  #401 (line in Coconut source)
    content_type, attrs = parseContentType(  #402 (line in Coconut source)
        maybe(b"", ident, lookup(hContentType, req.requestHeaders)))  #403 (line in Coconut source)
    _coconut_case_match_to_0 = content_type.lower()  #405 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #406 (line in Coconut source)
    if TYPE_CHECKING:  #406 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #406 (line in Coconut source)
    if _coconut_case_match_to_0 == b"application/x-www-form-urlencoded":  #406 (line in Coconut source)
        _coconut_case_match_check_0 = True  #406 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #406 (line in Coconut source)
        return _coconut_tail_call_of(Just)(UrlEncoded())  #407 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #408 (line in Coconut source)
        if TYPE_CHECKING:  #408 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #408 (line in Coconut source)
        if _coconut_case_match_to_0 == b"multipart/form-data":  #408 (line in Coconut source)
            _coconut_case_match_check_0 = True  #408 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #408 (line in Coconut source)
            return _coconut_tail_call_of(maybe)(nothing, _coconut_base_compose(Multipart, (Just, 0, False)), lookup(b"boundary", attrs))  #409 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #410 (line in Coconut source)
        return nothing  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestBodyType)  #398 (line in Coconut source)


_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def parseRequestBody(back_end: BackEnd[_coconut_typevar_C_3], req: Request) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[_coconut_typevar_C_3]]])]:  #414 (line in Coconut source)
    """
    parseRequestBody :: BackEnd y -> Request -> IO ([Param], [File y])
    -- a form's fields and files. ([], []) if it isn't a form.
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(parseRequestBodyEx)(defaultParseRequestBodyOptions, back_end, req)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequestBody)  #414 (line in Coconut source)


_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #422 (line in Coconut source)

@_coconut_tco  #429 (line in Coconut source)
def parseRequestBodyEx(  #422 (line in Coconut source)
    options: ParseRequestBodyOptions,  #423 (line in Coconut source)
    back_end: BackEnd[_coconut_typevar_C_4],  #424 (line in Coconut source)
    req: Request  #425 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[_coconut_typevar_C_4]]])]:  #426 (line in Coconut source)
    """
    parseRequestBodyEx :: ParseRequestBodyOptions -> BackEnd y -> Request -> IO ([Param], [File y])
    """  #429 (line in Coconut source)
    _coconut_case_match_to_1 = getRequestBodyType(req)  #430 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #431 (line in Coconut source)
    if TYPE_CHECKING:  #431 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #431 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #431 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #431 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #431 (line in Coconut source)
            _coconut_case_match_check_1 = True  #431 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #431 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(([], []))  #431 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #432 (line in Coconut source)
        if TYPE_CHECKING:  #432 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #432 (line in Coconut source)
            _coconut_match_set_name_body_type = _coconut_sentinel  #432 (line in Coconut source)
            body_type = _coconut_sentinel  #432 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #432 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #432 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #432 (line in Coconut source)
                _coconut_match_set_name_body_type = _coconut_match_temp_3[0]  #432 (line in Coconut source)
                _coconut_case_match_check_1 = True  #432 (line in Coconut source)
        if _coconut_case_match_check_1:  #432 (line in Coconut source)
            body_type = _coconut_match_set_name_body_type  #432 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #432 (line in Coconut source)
            return _coconut_tail_call_of(sinkRequestBodyEx)(  #432 (line in Coconut source)
                options, back_end, body_type, getRequestBodyChunk(req))  #433 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #430 (line in Coconut source)
        if TYPE_CHECKING:  #430 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #430 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #430 (line in Coconut source)
                _coconut.match_already_handled()  #430 (line in Coconut source)
            else:  #430 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #430 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #430 (line in Coconut source)

    raise _coconut_MatchError('match getRequestBodyType(req):', _coconut_case_match_to_1)  #430 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequestBodyEx)  #422 (line in Coconut source)


_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #437 (line in Coconut source)

@_coconut_tco  #444 (line in Coconut source)
def sinkRequestBody(  #437 (line in Coconut source)
    back_end: BackEnd[_coconut_typevar_C_5],  #438 (line in Coconut source)
    body_type: RequestBodyType,  #439 (line in Coconut source)
    popper: IO[bytes]  #440 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[_coconut_typevar_C_5]]])]:  #441 (line in Coconut source)
    """
    sinkRequestBody :: BackEnd y -> RequestBodyType -> IO ByteString -> IO ([Param], [File y])
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(sinkRequestBodyEx)(defaultParseRequestBodyOptions, back_end, body_type, popper)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkRequestBody)  #437 (line in Coconut source)


_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #448 (line in Coconut source)

@_coconut_tco  #457 (line in Coconut source)
def sinkRequestBodyEx(  #448 (line in Coconut source)
    options: ParseRequestBodyOptions,  #449 (line in Coconut source)
    back_end: BackEnd[_coconut_typevar_C_6],  #450 (line in Coconut source)
    body_type: RequestBodyType,  #451 (line in Coconut source)
    popper: IO[bytes]  #452 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[_coconut_typevar_C_6]]])]:  #453 (line in Coconut source)
    """
    sinkRequestBodyEx ::
        ParseRequestBodyOptions -> BackEnd y -> RequestBodyType -> IO ByteString -> IO ([Param], [File y])
    """  #457 (line in Coconut source)
    _coconut_case_match_to_2 = body_type  #458 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #459 (line in Coconut source)
    if TYPE_CHECKING:  #459 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #459 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, UrlEncoded):  #459 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is UrlEncoded and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, UrlEncoded, 'UrlEncoded', 0)  #459 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #459 (line in Coconut source)
            _coconut_case_match_check_2 = True  #459 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #459 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (_url_encoded(options, popper), []))  #459 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #460 (line in Coconut source)
        if TYPE_CHECKING:  #460 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #460 (line in Coconut source)
            _coconut_match_set_name_boundary = _coconut_sentinel  #460 (line in Coconut source)
            boundary = _coconut_sentinel  #460 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Multipart):  #460 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Multipart and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Multipart, 'Multipart', 1)  #460 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #460 (line in Coconut source)
                _coconut_match_set_name_boundary = _coconut_match_temp_5[0]  #460 (line in Coconut source)
                _coconut_case_match_check_2 = True  #460 (line in Coconut source)
        if _coconut_case_match_check_2:  #460 (line in Coconut source)
            boundary = _coconut_match_set_name_boundary  #460 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #460 (line in Coconut source)
            return _coconut_tail_call_of(IO)(  #460 (line in Coconut source)
                lambda: _Parts(options, back_end, boundary, popper).parse())  #461 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #458 (line in Coconut source)
        if TYPE_CHECKING:  #458 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #458 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, UrlEncoded) or _coconut.isinstance(_coconut_case_match_to_2, Multipart):  #458 (line in Coconut source)
                _coconut.match_already_handled()  #458 (line in Coconut source)
            else:  #458 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #458 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #458 (line in Coconut source)

    raise _coconut_MatchError('match body_type:', _coconut_case_match_to_2)  #458 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkRequestBodyEx)  #448 (line in Coconut source)


def _url_encoded(options: ParseRequestBodyOptions, popper: IO[bytes]) -> _coconut.typing.Sequence[Param]:  #465 (line in Coconut source)
    limit = _limit(options.prboMaxParmsSize)  #466 (line in Coconut source)
    body = b"".join(_up_to(limit, MaxParamSizeExceeded, _pieces(popper)))  #467 (line in Coconut source)
    return [((_coconut_comma_op))(  #468 (line in Coconut source)
        _check_name(options, name), value) for name, value in parseSimpleQuery(body)]  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_url_encoded)  #465 (line in Coconut source)


def _up_to(limit: float, error: _coconut.typing.Callable[[T.Any], Exception], pieces: _coconut.typing.Iterable[bytes]) -> _coconut.typing.Iterable[bytes]:  #473 (line in Coconut source)
    """The pieces, unless there's more than limit."""  #474 (line in Coconut source)
    seen, checked = itertools.tee(pieces)  #475 (line in Coconut source)
    totals = (  #476 (line in Coconut source)
        (itertools.accumulate)(  #479 (line in Coconut source)
        (map)(len, seen)))  #478 (line in Coconut source)
    return map(  #481 (line in Coconut source)
        lambda piece, total: piece if total <= limit else _raise(error(int(limit))),  #482 (line in Coconut source)
        checked,  #483 (line in Coconut source)
        totals)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_up_to)  #473 (line in Coconut source)


def _raise(exc: Exception) -> T.Any:  #488 (line in Coconut source)
    raise exc  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #488 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def _check_name(options: ParseRequestBodyOptions, name: bytes) -> bytes:  #492 (line in Coconut source)
    _coconut_where_limit_0 = _limit(options.prboKeyLength)  #494 (line in Coconut source)


    if len(name) <= _coconut_where_limit_0:  #493 (line in Coconut source)
        return name  #493 (line in Coconut source)
    return _coconut_tail_call_of(_raise)(ParamNameTooLong(name, int(_coconut_where_limit_0)))  #493 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_name)  #492 (line in Coconut source)


class _Parts():  #497 (line in Coconut source)
    """
    A parser of a multipart body, which only has as much of it in memory as it
    needs to look for the next boundary in.
    """  #501 (line in Coconut source)
    __slots__ = ("options", "back_end", "delimiter", "pieces", "buffer", "sizes")  #502 (line in Coconut source)

    def __init__(  #504 (line in Coconut source)
        self,  #505 (line in Coconut source)
        options: ParseRequestBodyOptions,  #506 (line in Coconut source)
        back_end: T.Any,  #507 (line in Coconut source)
        boundary: bytes,  #508 (line in Coconut source)
        popper: IO[bytes]  #509 (line in Coconut source)
        ) -> None:  #510 (line in Coconut source)
        self.options = options  # NOQA (a parser's state)  #511 (line in Coconut source)
        self.back_end = back_end  # NOQA (a parser's state)  #512 (line in Coconut source)
        self.delimiter = b"\r\n--" + boundary  # NOQA (a parser's state)  #513 (line in Coconut source)
        self.pieces = iter(_pieces(popper))  # NOQA (a parser's state)  #514 (line in Coconut source)
        # (the first one doesn't need to have a line before it)
        self.buffer = bytearray(b"\r\n")  # NOQA (what's been read, but not used)  #516 (line in Coconut source)
        self.sizes = {"params": 0, "files": 0}  # NOQA (how much there's been)  #517 (line in Coconut source)


    def _more(self) -> bool:  #519 (line in Coconut source)
        """Read another piece, if there is one."""  #520 (line in Coconut source)
        piece = next(self.pieces, b"")  #521 (line in Coconut source)
        self.buffer.extend(piece)  # NOQA (a buffer)  #522 (line in Coconut source)
        return bool(piece)  #523 (line in Coconut source)


    def _take(self, n: int) -> bytes:  #525 (line in Coconut source)
        taken = bytes(self.buffer[:n])  #526 (line in Coconut source)
        del self.buffer[:n]  # NOQA (a parser's state)  #527 (line in Coconut source)
        return taken  #528 (line in Coconut source)


    def _until_delimiter(self) -> _coconut.typing.Iterable[bytes]:  #530 (line in Coconut source)
        """What comes before the next boundary, in pieces."""  #531 (line in Coconut source)

        def more() -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, T.Any])]:  #533 (line in Coconut source)
            at = self.buffer.find(self.delimiter)  #534 (line in Coconut source)
            if at == 0:  #535 (line in Coconut source)
                return None  #536 (line in Coconut source)
            # (the end of what there is could be the start of a boundary)
            ready = at if at > 0 else len(self.buffer) - len(self.delimiter)  #538 (line in Coconut source)
            if ready > 0:  #539 (line in Coconut source)
                return (self._take(ready), ())  #540 (line in Coconut source)
            if not self._more():  #541 (line in Coconut source)
                # (it ended without one)
                return (self._take(len(self.buffer)), ()) if self.buffer else None  #543 (line in Coconut source)
            return (b"", ())  #544 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(more, None, lambda: {"_coconut": lambda: _coconut, "bytes": lambda: bytes, "T": lambda: T})  #533 (line in Coconut source)


        return (filter)(bool, unfold(lambda _: more(), ()))  #546 (line in Coconut source)


    @_coconut_tco  #548 (line in Coconut source)
    def _line(self) -> _coconut.typing.Optional[bytes]:  #548 (line in Coconut source)
        """The next line, or None at the end."""  #549 (line in Coconut source)
        limit = _limit(self.options.prboMaxHeaderLineLength)  #550 (line in Coconut source)
        while b"\n" not in self.buffer:  #551 (line in Coconut source)
            if len(self.buffer) > limit:  #552 (line in Coconut source)
                raise HeaderLineTooLong(int(limit))  #553 (line in Coconut source)
            if not self._more():  #554 (line in Coconut source)
                return None  #555 (line in Coconut source)
        line = self._take(self.buffer.index(b"\n") + 1).rstrip(b"\r\n")  #556 (line in Coconut source)
        if len(line) <= limit:  #557 (line in Coconut source)
            return line  #557 (line in Coconut source)
        return _coconut_tail_call_of(_raise)(HeaderLineTooLong(int(limit)))  #557 (line in Coconut source)


    def _headers(self) -> _coconut.typing.Optional[T.Mapping[bytes, bytes]]:  #559 (line in Coconut source)
        """The header of a part, by its names in lowercase."""  #560 (line in Coconut source)
        limit = _limit(self.options.prboMaxHeaderLines)  #561 (line in Coconut source)
        lines = list(  #562 (line in Coconut source)
            (_up_to_lines)(limit, itertools.takewhile(bool, iter(self._line, None))))  #563 (line in Coconut source)
        return ({  #565 (line in Coconut source)
                name.strip().lower(): value.strip()  #567 (line in Coconut source)
                for name, _colon, value in map(_coconut.operator.methodcaller("partition", b":"), lines)}  #568 (line in Coconut source)
            or None)  #570 (line in Coconut source)


    def _counting(  #573 (line in Coconut source)
        self,  #574 (line in Coconut source)
        kind: str,  #575 (line in Coconut source)
        own: float,  #576 (line in Coconut source)
        total: float,  #577 (line in Coconut source)
        error: _coconut.typing.Callable[[T.Any], Exception],  #578 (line in Coconut source)
        pieces: _coconut.typing.Iterable[bytes]) -> _coconut.typing.Iterable[bytes]:  #579 (line in Coconut source)
        """The pieces, unless they're more than own, or make more than total of their kind."""  #581 (line in Coconut source)
        left = total - self.sizes[kind]  #582 (line in Coconut source)
        limit = min(own, left)  #583 (line in Coconut source)

        def counted(piece: bytes) -> bytes:  #585 (line in Coconut source)
            self.sizes[kind] += len(piece)  # NOQA (a parser's state)  #586 (line in Coconut source)
            return piece  #587 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted, None, lambda: {"bytes": lambda: bytes})  #585 (line in Coconut source)


        return map(  #589 (line in Coconut source)
            counted,  #590 (line in Coconut source)
            _up_to(limit, lambda _: error(int(own if own <= left else total)), pieces))  #591 (line in Coconut source)


    def parse(self) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[Param], _coconut.typing.Sequence[File[T.Any]]]):  #594 (line in Coconut source)
        # (whatever's before the first boundary is ignored)
        consume(self._until_delimiter())  #596 (line in Coconut source)
        parts = list(unfold(lambda _: self._part(), ()))  #597 (line in Coconut source)
        return (  #598 (line in Coconut source)
            [value for is_file, value in parts if is_file is False],  #599 (line in Coconut source)
            [value for is_file, value in parts if is_file is True])  #600 (line in Coconut source)


    def _part(self) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut.typing.Optional[bool], T.Any]), T.Any])]:  #603 (line in Coconut source)
        """The next part, as whether it's a file and what it is, or None after the last one."""  #604 (line in Coconut source)
        self._take(len(self.delimiter))  #605 (line in Coconut source)
        after = self._line()  #606 (line in Coconut source)
        if after is None or after.startswith(b"--"):  #607 (line in Coconut source)
            # (whatever's after the last one is ignored too, but it has to be read)
            self.buffer.clear()  # NOQA (a buffer)  #609 (line in Coconut source)
            consume(self.pieces)  #610 (line in Coconut source)
            return None  #611 (line in Coconut source)
        headers = self._headers()  #612 (line in Coconut source)
        found = self._found(({} if headers is None else headers), self._until_delimiter())  #613 (line in Coconut source)
        return (found, ())  #614 (line in Coconut source)


    def _found(  #616 (line in Coconut source)
        self,  #617 (line in Coconut source)
        headers: T.Mapping[bytes, bytes],  #618 (line in Coconut source)
        pieces: _coconut.typing.Iterable[bytes]) -> (  #619 (line in Coconut source)
        _coconut.typing.Tuple[_coconut.typing.Optional[bool], T.Any]):  #620 (line in Coconut source)
        options = self.options  #621 (line in Coconut source)
        attrs = parseContentType(headers.get(b"content-disposition", b""))[1]  #622 (line in Coconut source)
        found = lookup(b"name", attrs)  #623 (line in Coconut source)
        # (one without a name is ignored)
        if (isinstance)(found, Nothing):  #625 (line in Coconut source)
            consume(pieces)  #626 (line in Coconut source)
            return (None, None)  #627 (line in Coconut source)
        name = _check_name(options, found.x)  #628 (line in Coconut source)
        _coconut_case_match_to_3 = lookup(b"filename", attrs)  #629 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #630 (line in Coconut source)
        if TYPE_CHECKING:  #630 (line in Coconut source)
            _coconut_match_set_name_file_name = _coconut_sentinel  #630 (line in Coconut source)
            file_name = _coconut_sentinel  #630 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #630 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #630 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #630 (line in Coconut source)
                _coconut_match_set_name_file_name = _coconut_match_temp_6[0]  #630 (line in Coconut source)
                _coconut_case_match_check_3 = True  #630 (line in Coconut source)
        if _coconut_case_match_check_3:  #630 (line in Coconut source)
            file_name = _coconut_match_set_name_file_name  #630 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #630 (line in Coconut source)
            return (  #631 (line in Coconut source)
                True,  #632 (line in Coconut source)
                self._file(  #633 (line in Coconut source)
                    name,  #634 (line in Coconut source)
                    file_name,  #635 (line in Coconut source)
                    headers.get(b"content-type", b"application/octet-stream"),  #636 (line in Coconut source)
                    pieces))  #637 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #640 (line in Coconut source)
            limit = _limit(options.prboMaxParmsSize)  #641 (line in Coconut source)
            return (  #642 (line in Coconut source)
                False, (  #643 (line in Coconut source)
                    name,  #645 (line in Coconut source)
                    b"".join(  #646 (line in Coconut source)
                        self._counting(  #647 (line in Coconut source)
                            "params", limit, limit, MaxParamSizeExceeded, pieces))))  #648 (line in Coconut source)


    def _file(  #654 (line in Coconut source)
        self,  #655 (line in Coconut source)
        name: bytes,  #656 (line in Coconut source)
        file_name: bytes,  #657 (line in Coconut source)
        content_type: bytes,  #658 (line in Coconut source)
        pieces: _coconut.typing.Iterable[bytes]  #659 (line in Coconut source)
        ) -> File[T.Any]:  #660 (line in Coconut source)
        options = self.options  #661 (line in Coconut source)
        limit = _limit(options.prboMaxNumFiles)  #662 (line in Coconut source)
        self.sizes["number"] = self.sizes.get("number", 0) + 1  # NOQA (a parser's state)  #663 (line in Coconut source)
        if self.sizes["number"] > limit:  #664 (line in Coconut source)
            raise MaxFileNumberExceeded(int(limit))  #665 (line in Coconut source)
        counted = iter(self._counting(  #666 (line in Coconut source)
            "files",  #667 (line in Coconut source)
            _limit(options.prboMaxFileSize),  #668 (line in Coconut source)
            _limit(options.prboMaxFilesSize),  #669 (line in Coconut source)
            MaxFileSizeExceeded,  #670 (line in Coconut source)
            pieces))  #671 (line in Coconut source)
        contents = unIO(  #673 (line in Coconut source)
            self.back_end(  #674 (line in Coconut source)
                name, FileInfo(file_name, content_type, ()), IO(lambda: next(counted, b""))))  #675 (line in Coconut source)
        # (it might not have wanted all of it)
        consume(counted)  #679 (line in Coconut source)
        return (name, FileInfo(file_name, content_type, contents))  #680 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #680 (line in Coconut source)

def _up_to_lines(limit: float, lines: _coconut.typing.Iterable[bytes]) -> _coconut.typing.Iterable[bytes]:  #683 (line in Coconut source)
    return map(  #684 (line in Coconut source)
        lambda i, line: line if i < limit else _raise(TooManyHeaderLines(int(limit))),  #685 (line in Coconut source)
        count(),  #686 (line in Coconut source)
        lines)  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_up_to_lines)  #683 (line in Coconut source)


__all__ = [  #691 (line in Coconut source)
    "FileInfo",  #692 (line in Coconut source)
    "lbsBackEnd",  #693 (line in Coconut source)
    "tempFileBackEnd",  #694 (line in Coconut source)
    "tempFileBackEndOpts",  #695 (line in Coconut source)
    "RequestParseException",  #696 (line in Coconut source)
    "MaxParamSizeExceeded",  #697 (line in Coconut source)
    "ParamNameTooLong",  #698 (line in Coconut source)
    "MaxFileNumberExceeded",  #699 (line in Coconut source)
    "MaxFileSizeExceeded",  #700 (line in Coconut source)
    "TooManyHeaderLines",  #701 (line in Coconut source)
    "HeaderLineTooLong",  #702 (line in Coconut source)
    "ParseRequestBodyOptions",  #703 (line in Coconut source)
    "defaultParseRequestBodyOptions",  #704 (line in Coconut source)
    "noLimitParseRequestBodyOptions",  #705 (line in Coconut source)
    "setMaxRequestKeyLength",  #706 (line in Coconut source)
    "clearMaxRequestKeyLength",  #707 (line in Coconut source)
    "setMaxRequestNumFiles",  #708 (line in Coconut source)
    "clearMaxRequestNumFiles",  #709 (line in Coconut source)
    "setMaxRequestFileSize",  #710 (line in Coconut source)
    "clearMaxRequestFileSize",  #711 (line in Coconut source)
    "setMaxRequestFilesSize",  #712 (line in Coconut source)
    "clearMaxRequestFilesSize",  #713 (line in Coconut source)
    "setMaxRequestParmsSize",  #714 (line in Coconut source)
    "clearMaxRequestParmsSize",  #715 (line in Coconut source)
    "setMaxHeaderLines",  #716 (line in Coconut source)
    "clearMaxHeaderLines",  #717 (line in Coconut source)
    "setMaxHeaderLineLength",  #718 (line in Coconut source)
    "clearMaxHeaderLineLength",  #719 (line in Coconut source)
    "parseContentType",  #720 (line in Coconut source)
    "parseHttpAccept",  #721 (line in Coconut source)
    "RequestBodyType",  #722 (line in Coconut source)
    "getRequestBodyType",  #723 (line in Coconut source)
    "parseRequestBody",  #724 (line in Coconut source)
    "parseRequestBodyEx",  #725 (line in Coconut source)
    "sinkRequestBody",  #726 (line in Coconut source)
    "sinkRequestBodyEx",  #727 (line in Coconut source)
    "Param",  #728 (line in Coconut source)
    "File",  #729 (line in Coconut source)
    "BackEnd",  #730 (line in Coconut source)
    "UrlEncoded",  #731 (line in Coconut source)
    "Multipart"]  #732 (line in Coconut source)
