#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6b9ef30

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/Simple/LargeObjects.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.LargeObjects: bytes in the database that can be
read and written in parts, like a file, but only within a transaction. Each
has an Oid, for a table to keep.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Exception import catch  #11 (line in Coconut source)
from prelude.Control.Exception import throwIO  #11 (line in Coconut source)
from prelude.Control.Monad import mapM_  #12 (line in Coconut source)
import prelude.Database.PostgreSQL.LibPQ as PQ  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import AbsoluteSeek  #14 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Oid  #14 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import RelativeSeek  #14 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import SeekFromEnd  #14 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import SeekMode  #14 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Connection  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import _error_of  #17 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import withConnection  #17 (line in Coconut source)
from prelude.System.IO import AppendMode  #22 (line in Coconut source)
from prelude.System.IO import IOMode  #22 (line in Coconut source)
from prelude.System.IO import ReadMode  #22 (line in Coconut source)
from prelude.System.IO import ReadWriteMode  #22 (line in Coconut source)
from prelude.System.IO import WriteMode  #22 (line in Coconut source)
from prelude.System.IO import withBinaryFile  #22 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)


#: newtype LoFd
#: -- an open large object
if TYPE_CHECKING:  #30 (line in Coconut source)
    LoFd = _coconut.TypeAliasType("LoFd", 'int')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    LoFd = _coconut_type_alias('LoFd', 'int', _coconut.globals())  #30 (line in Coconut source)


_CHUNK = 1 << 18  #32 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #35 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def _with(conn: Connection, action: _coconut.typing.Callable[[PQ.Connection], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #35 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _coconut_lambda_0(err: PQ.LibPQError):  #39 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(  #39 (line in Coconut source)
                    _error_of(err.diagnostics) if err.diagnostics else err)  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #36 (line in Coconut source)
            lambda: {"PQ": lambda: PQ})  #39 (line in Coconut source)



    return _coconut_tail_call_of(catch)(  #36 (line in Coconut source)
        withConnection(conn, action),  #37 (line in Coconut source)
        (_coconut_lambda_0))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #35 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def loCreat(conn: Connection) -> IO[Oid]:  #46 (line in Coconut source)
    """
    loCreat :: Connection -> IO Oid
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(_with)(conn, PQ.loCreat)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loCreat)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def loCreate(conn: Connection, oid: Oid) -> IO[Oid]:  #53 (line in Coconut source)
    """
    loCreate :: Connection -> Oid -> IO Oid
    -- with an Oid that nothing has
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(_with)(conn, _coconut_complex_partial(PQ.loCreate, {1: oid}, 2, ()))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loCreate)  #53 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def loImport(conn: Connection, path: str) -> IO[Oid]:  #61 (line in Coconut source)
    """
    loImport :: Connection -> FilePath -> IO Oid
    -- a new one, from a file
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of((bind))(loCreat(conn), _coconut_partial(_imported, conn, path))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loImport)  #61 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def loImportWithOid(conn: Connection, path: str, oid: Oid) -> IO[Oid]:  #69 (line in Coconut source)
    """
    loImportWithOid :: Connection -> FilePath -> Oid -> IO Oid
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of((bind))(loCreate(conn, oid), _coconut_partial(_imported, conn, path))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loImportWithOid)  #69 (line in Coconut source)


@do  #76 (line in Coconut source)
async def _imported(conn: Connection, path: str, oid: Oid) -> IO[Oid]:  #77 (line in Coconut source)
    fd = await loOpen(conn, oid, WriteMode())  #78 (line in Coconut source)
    await withBinaryFile(  #79 (line in Coconut source)
        path, ReadMode(), lambda file: mapM_(_coconut_partial(loWrite, conn, fd), _chunks_of(file)))  #80 (line in Coconut source)
    await loClose(conn, fd)  #82 (line in Coconut source)
    return pure(oid)  #83 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_imported)  #76 (line in Coconut source)


def _chunks_of(file: T.Any) -> _coconut.typing.Iterable[bytes]:  #86 (line in Coconut source)
    return takewhile(  #86 (line in Coconut source)
        (_coconut_complex_partial(_coconut.operator.ne, {1: b""}, 2, ())), map(lambda _: file.read(_CHUNK), count()))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks_of)  #86 (line in Coconut source)


@do  #91 (line in Coconut source)
async def loExport(conn: Connection, oid: Oid, path: str) -> IO[Unit]:  #92 (line in Coconut source)
    """
    loExport :: Connection -> Oid -> FilePath -> IO ()
    -- to a file
    """  #96 (line in Coconut source)
    fd = await loOpen(conn, oid, ReadMode())  #97 (line in Coconut source)
    await withBinaryFile(path, WriteMode(), _coconut_partial(_copied, conn, fd))  #98 (line in Coconut source)
    return loClose(conn, fd)  #99 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(loExport)  #91 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _copied(conn: Connection, fd: LoFd, file: T.Any) -> IO[Unit]:  #102 (line in Coconut source)
    return _coconut_tail_call_of((bind))(loRead(conn, fd, _CHUNK), (lambda data_:  #103 (line in Coconut source)
        ((bind)(IO(lambda: file.write(data_)), (lambda _: _copied(conn, fd, file)))  #104 (line in Coconut source)
        if data_  #105 (line in Coconut source)
        else pure(()))))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copied)  #102 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def loOpen(conn: Connection, oid: Oid, mode: IOMode) -> IO[LoFd]:  #110 (line in Coconut source)
    """
    loOpen :: Connection -> Oid -> IOMode -> IO LoFd
    -- (unlike a file, one that's opened with WriteMode keeps what it has)
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(_with)(conn, _coconut_complex_partial(PQ.loOpen, {1: oid, 2: mode}, 3, ()))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loOpen)  #110 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def loWrite(conn: Connection, fd: LoFd, data_: bytes) -> IO[int]:  #118 (line in Coconut source)
    """
    loWrite :: Connection -> LoFd -> ByteString -> IO Int
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(_with)(conn, _coconut_complex_partial(PQ.loWrite, {1: fd, 2: data_}, 3, ()))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loWrite)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def loRead(conn: Connection, fd: LoFd, size: int) -> IO[bytes]:  #125 (line in Coconut source)
    """
    loRead :: Connection -> LoFd -> Int -> IO ByteString
    -- at most so many bytes; b"" is the end
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_with)(conn, _coconut_complex_partial(PQ.loRead, {1: fd, 2: size}, 3, ()))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loRead)  #125 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def loSeek(conn: Connection, fd: LoFd, mode: SeekMode, offset: int) -> IO[int]:  #133 (line in Coconut source)
    """
    loSeek :: Connection -> LoFd -> SeekMode -> Int -> IO Int
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(_with)(conn, _coconut_complex_partial(PQ.loSeek, {1: fd, 2: mode, 3: offset}, 4, ()))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loSeek)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def loTell(conn: Connection, fd: LoFd) -> IO[int]:  #140 (line in Coconut source)
    """
    loTell :: Connection -> LoFd -> IO Int
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(_with)(conn, _coconut_complex_partial(PQ.loTell, {1: fd}, 2, ()))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loTell)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def loTruncate(conn: Connection, fd: LoFd, size: int) -> IO[Unit]:  #147 (line in Coconut source)
    """
    loTruncate :: Connection -> LoFd -> Int -> IO ()
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(_with)(conn, _coconut_complex_partial(PQ.loTruncate, {1: fd, 2: size}, 3, ()))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loTruncate)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def loClose(conn: Connection, fd: LoFd) -> IO[Unit]:  #154 (line in Coconut source)
    """
    loClose :: Connection -> LoFd -> IO ()
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(_with)(conn, _coconut_complex_partial(PQ.loClose, {1: fd}, 2, ()))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loClose)  #154 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def loUnlink(conn: Connection, oid: Oid) -> IO[Unit]:  #161 (line in Coconut source)
    """
    loUnlink :: Connection -> Oid -> IO ()
    -- deletes it
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_with)(conn, _coconut_complex_partial(PQ.loUnlink, {1: oid}, 2, ()))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loUnlink)  #161 (line in Coconut source)


__all__ = [  #169 (line in Coconut source)
    "Oid",  #170 (line in Coconut source)
    "IOMode",  #171 (line in Coconut source)
    "ReadMode",  #172 (line in Coconut source)
    "WriteMode",  #173 (line in Coconut source)
    "AppendMode",  #174 (line in Coconut source)
    "ReadWriteMode",  #175 (line in Coconut source)
    "SeekMode",  #176 (line in Coconut source)
    "AbsoluteSeek",  #177 (line in Coconut source)
    "RelativeSeek",  #178 (line in Coconut source)
    "SeekFromEnd",  #179 (line in Coconut source)
    "LoFd",  #180 (line in Coconut source)
    "loCreat",  #181 (line in Coconut source)
    "loCreate",  #182 (line in Coconut source)
    "loImport",  #183 (line in Coconut source)
    "loImportWithOid",  #184 (line in Coconut source)
    "loOpen",  #185 (line in Coconut source)
    "loWrite",  #186 (line in Coconut source)
    "loRead",  #187 (line in Coconut source)
    "loSeek",  #188 (line in Coconut source)
    "loTell",  #189 (line in Coconut source)
    "loTruncate",  #190 (line in Coconut source)
    "loClose",  #191 (line in Coconut source)
    "loUnlink"]  #192 (line in Coconut source)
