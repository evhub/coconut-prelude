#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x73969a50

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/HTTP/Semantics/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Semantics.Types (the http-semantics package): what requests and
responses are, whichever version of HTTP they go by.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #11 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #12 (line in Coconut source)
from prelude.Data.IORef import IORef  #13 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #14 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderTable  #15 (line in Coconut source)


#: type Scheme = ByteString
if TYPE_CHECKING:  #19 (line in Coconut source)
    Scheme = _coconut.TypeAliasType("Scheme", 'bytes')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Scheme = _coconut_type_alias('Scheme', 'bytes', _coconut.globals())  #19 (line in Coconut source)

#: type Authority = String
if TYPE_CHECKING:  #21 (line in Coconut source)
    Authority = _coconut.TypeAliasType("Authority", 'str')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Authority = _coconut_type_alias('Authority', 'str', _coconut.globals())  #21 (line in Coconut source)

#: type Path = ByteString
if TYPE_CHECKING:  #23 (line in Coconut source)
    Path = _coconut.TypeAliasType("Path", 'bytes')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Path = _coconut_type_alias('Path', 'bytes', _coconut.globals())  #23 (line in Coconut source)

#: type FileOffset = Int64
if TYPE_CHECKING:  #25 (line in Coconut source)
    FileOffset = _coconut.TypeAliasType("FileOffset", 'int')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    FileOffset = _coconut_type_alias('FileOffset', 'int', _coconut.globals())  #25 (line in Coconut source)

#: type ByteCount = Int64
if TYPE_CHECKING:  #27 (line in Coconut source)
    ByteCount = _coconut.TypeAliasType("ByteCount", 'int')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    ByteCount = _coconut_type_alias('ByteCount', 'int', _coconut.globals())  #27 (line in Coconut source)



class FileSpec(_coconut.NamedTuple("FileSpec", [("path", 'str'), ("offset", 'FileOffset'), ("size", 'ByteCount')])):  #30 (line in Coconut source)
    """
    data FileSpec = FileSpec FilePath FileOffset ByteCount
    -- part of a file
    """  #34 (line in Coconut source)


    #: type PositionRead = FileOffset -> ByteCount -> IO ByteString
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('path', 'offset', 'size')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        path: str  #30 (line in Coconut source)
        offset: FileOffset  #30 (line in Coconut source)
        size: ByteCount  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, offset, size,) = _coconut.data_field_getters(3)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'offset', 'size'))  #30 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    PositionRead = _coconut.TypeAliasType("PositionRead", '_coconut.typing.Callable[[FileOffset, ByteCount], IO[bytes]]')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    PositionRead = _coconut_type_alias('PositionRead', '_coconut.typing.Callable[[FileOffset, ByteCount], IO[bytes]]', _coconut.globals())  #38 (line in Coconut source)



class _coconut_union_Sentinel(_coconut.union_base):  #41 (line in Coconut source)
    """
    data Sentinel = Closer (IO ()) | Refresher (IO ())
    -- what to do with a file once it's been read, or each time some of it is
    """  #45 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Closer], _coconut.typing.Type[Refresher]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Sentinel]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('Closer', 'Refresher')  #41 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Sentinel = _coconut.class_named(_coconut_py_str('Sentinel'))(_coconut_union_Sentinel)  #41 (line in Coconut source)
class Closer(_coconut_union_Sentinel, _coconut.NamedTuple("Closer", [("action", 'IO[Unit]')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('action',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        action: IO[Unit]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #46 (line in Coconut source)
class Refresher(_coconut_union_Sentinel, _coconut.NamedTuple("Refresher", [("action", 'IO[Unit]')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('action',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        action: IO[Unit]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #47 (line in Coconut source)


#: type PositionReadMaker = FilePath -> IO (PositionRead, Sentinel)
if TYPE_CHECKING:  #41 (line in Coconut source)
    Sentinel: _coconut.typing.TypeAlias = Closer | Refresher  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_Sentinel.__union_variants__ = (Closer, Refresher)  #41 (line in Coconut source)
    _coconut_union_Sentinel.__union__ = _coconut_union_Sentinel  #41 (line in Coconut source)
    Sentinel = _coconut_union_Sentinel  #41 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    PositionReadMaker = _coconut.TypeAliasType("PositionReadMaker", '_coconut.typing.Callable[[str], IO[(_coconut.typing.Tuple[PositionRead, Sentinel])]]')  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    PositionReadMaker = _coconut_type_alias('PositionReadMaker', '_coconut.typing.Callable[[str], IO[(_coconut.typing.Tuple[PositionRead, Sentinel])]]', _coconut.globals())  #51 (line in Coconut source)



@_coconut_tco  #54 (line in Coconut source)
def defaultPositionReadMaker(path: str) -> IO[(_coconut.typing.Tuple[PositionRead, Sentinel])]:  #54 (line in Coconut source)
    """
    defaultPositionReadMaker :: PositionReadMaker
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: open(path, "rb")).__fmap__)(  #58 (line in Coconut source)
        lambda f: (_coconut_partial(_read_at, f), Closer(IO(lambda: ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := f.close()) else () if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else () if (__coconut_none_coalesce_0__ := f.close()) is None else __coconut_none_coalesce_0__)))))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultPositionReadMaker)  #54 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _read_at(f: T.BinaryIO, offset: int, size: int) -> IO[bytes]:  #63 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #63 (line in Coconut source)
        lambda: (f.seek(offset), f.read(size))[1])  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_at)  #63 (line in Coconut source)


class StreamTerminated(Exception):  #68 (line in Coconut source)
    """
    data StreamTerminated = StreamPushedFinal | StreamCancelled | StreamOutOfScope
    -- an exception: nothing can be added to a body that's over
    """  #72 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #74 (line in Coconut source)
        return type(self) is type(other)  #74 (line in Coconut source)

    def __hash__(self) -> int:  #75 (line in Coconut source)
        return hash(type(self))  #75 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #75 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #75 (line in Coconut source)

class StreamPushedFinal(StreamTerminated):  #78 (line in Coconut source)
    """StreamPushedFinal :: StreamTerminated -- by outBodyPushFinal"""  #79 (line in Coconut source)


class StreamCancelled(StreamTerminated):  #82 (line in Coconut source)
    """StreamCancelled :: StreamTerminated -- by outBodyCancel"""  #83 (line in Coconut source)


class StreamOutOfScope(StreamTerminated):  #86 (line in Coconut source)
    """StreamOutOfScope :: StreamTerminated -- the body's function has returned"""  #87 (line in Coconut source)


class OutBodyIface(_coconut.NamedTuple("OutBodyIface", [("outBodyUnmask", '_coconut.typing.Callable[[IO], IO]'), ("outBodyPush", '_coconut.typing.Callable[[Builder], IO[Unit]]'), ("outBodyPushFinal", '_coconut.typing.Callable[[Builder], IO[Unit]]'), ("outBodyCancel", '_coconut.typing.Callable[[Maybe[BaseException]], IO[Unit]]'), ("outBodyFlush", 'IO[Unit]')])):  #90 (line in Coconut source)
    """
    data OutBodyIface = OutBodyIface {
        outBodyUnmask :: forall x. IO x -> IO x,
        outBodyPush :: Builder -> IO (),
        outBodyPushFinal :: Builder -> IO (),           -- and nothing after it
        outBodyCancel :: Maybe SomeException -> IO (),  -- the other side won't take it for the whole body
        outBodyFlush :: IO ()
    }
    """  #105 (line in Coconut source)


    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('outBodyUnmask', 'outBodyPush', 'outBodyPushFinal', 'outBodyCancel', 'outBodyFlush')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        outBodyUnmask: _coconut.typing.Callable[[IO], IO]  #90 (line in Coconut source)
        outBodyPush: _coconut.typing.Callable[[Builder], IO[Unit]]  #90 (line in Coconut source)
        outBodyPushFinal: _coconut.typing.Callable[[Builder], IO[Unit]]  #90 (line in Coconut source)
        outBodyCancel: _coconut.typing.Callable[[Maybe[BaseException]], IO[Unit]]  #90 (line in Coconut source)
        outBodyFlush: IO[Unit]  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outBodyUnmask, outBodyPush, outBodyPushFinal, outBodyCancel, outBodyFlush,) = _coconut.data_field_getters(5)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outBodyUnmask', 'outBodyPush', 'outBodyPushFinal', 'outBodyCancel', 'outBodyFlush'))  #90 (line in Coconut source)

class _coconut_union_OutBody(_coconut.union_base):  #108 (line in Coconut source)
    """
    data OutBody = OutBodyNone
                 | OutBodyStreaming ((Builder -> IO ()) -> IO () -> IO ())
                 | OutBodyStreamingIface (OutBodyIface -> IO ())
                 | OutBodyBuilder Builder
                 | OutBodyFile FileSpec
    """  #115 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    if TYPE_CHECKING:  #108 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OutBodyNone], _coconut.typing.Type[OutBodyStreaming], _coconut.typing.Type[OutBodyStreamingIface], _coconut.typing.Type[OutBodyBuilder], _coconut.typing.Type[OutBodyFile]], ...]]'  #108 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OutBody]]'  #108 (line in Coconut source)
    else:  #108 (line in Coconut source)
        _coconut_union_variants = ('OutBodyNone', 'OutBodyStreaming', 'OutBodyStreamingIface', 'OutBodyBuilder', 'OutBodyFile')  #108 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_OutBody = _coconut.class_named(_coconut_py_str('OutBody'))(_coconut_union_OutBody)  #108 (line in Coconut source)
class OutBodyNone(_coconut_union_OutBody, _coconut.collections.namedtuple("OutBodyNone", ()), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ()  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)

class OutBodyStreaming(_coconut_union_OutBody, _coconut.NamedTuple("OutBodyStreaming", [("body", '_coconut.typing.Callable[[_coconut.typing.Callable[[Builder], IO[Unit]], IO[Unit]], IO[T.Any]]')]), _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('body',)  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        body: _coconut.typing.Callable[[_coconut.typing.Callable[[Builder], IO[Unit]], IO[Unit]], IO[T.Any]]  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #117 (line in Coconut source)
class OutBodyStreamingIface(_coconut_union_OutBody, _coconut.NamedTuple("OutBodyStreamingIface", [("body", '_coconut.typing.Callable[[OutBodyIface], IO[T.Any]]')]), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('body',)  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        body: _coconut.typing.Callable[[OutBodyIface], IO[T.Any]]  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #118 (line in Coconut source)
class OutBodyBuilder(_coconut_union_OutBody, _coconut.NamedTuple("OutBodyBuilder", [("builder", 'Builder')]), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('builder',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        builder: Builder  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (builder,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('builder',))  #119 (line in Coconut source)
class OutBodyFile(_coconut_union_OutBody, _coconut.NamedTuple("OutBodyFile", [("spec", 'FileSpec')]), _coconut.union_variant):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('spec',)  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        spec: FileSpec  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spec,) = _coconut.data_field_getters(1)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spec',))  #120 (line in Coconut source)


#: type TrailersMaker = Maybe ByteString -> IO NextTrailersMaker
#: -- called with each piece of a body, and then with Nothing
if TYPE_CHECKING:  #108 (line in Coconut source)
    OutBody: _coconut.typing.TypeAlias = OutBodyNone | OutBodyStreaming | OutBodyStreamingIface | OutBodyBuilder | OutBodyFile  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    _coconut_union_OutBody.__union_variants__ = (OutBodyNone, OutBodyStreaming, OutBodyStreamingIface, OutBodyBuilder, OutBodyFile)  #108 (line in Coconut source)
    _coconut_union_OutBody.__union__ = _coconut_union_OutBody  #108 (line in Coconut source)
    OutBody = _coconut_union_OutBody  #108 (line in Coconut source)

if TYPE_CHECKING:  #125 (line in Coconut source)
    TrailersMaker = _coconut.TypeAliasType("TrailersMaker", '_coconut.typing.Callable[[Maybe[bytes]], IO[AnyNextTrailersMaker]]')  # type: _coconut.typing.TypeAlias  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    TrailersMaker = _coconut_type_alias('TrailersMaker', '_coconut.typing.Callable[[Maybe[bytes]], IO[AnyNextTrailersMaker]]', _coconut.globals())  #125 (line in Coconut source)



class _coconut_union_AnyNextTrailersMaker(_coconut.union_base):  #128 (line in Coconut source)
    """
    data NextTrailersMaker = NextTrailersMaker TrailersMaker | Trailers [Header]
    """  #131 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    if TYPE_CHECKING:  #128 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NextTrailersMaker], _coconut.typing.Type[Trailers]], ...]]'  #128 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyNextTrailersMaker]]'  #128 (line in Coconut source)
    else:  #128 (line in Coconut source)
        _coconut_union_variants = ('NextTrailersMaker', 'Trailers')  #128 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyNextTrailersMaker = _coconut.class_named(_coconut_py_str('AnyNextTrailersMaker'))(_coconut_union_AnyNextTrailersMaker)  #128 (line in Coconut source)
class NextTrailersMaker(_coconut_union_AnyNextTrailersMaker, _coconut.NamedTuple("NextTrailersMaker", [("maker", 'TrailersMaker')]), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('maker',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        maker: TrailersMaker  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maker,) = _coconut.data_field_getters(1)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maker',))  #132 (line in Coconut source)
class Trailers(_coconut_union_AnyNextTrailersMaker, _coconut.NamedTuple("Trailers", [("fields", '_coconut.typing.Sequence[Header]')]), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('fields',)  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        fields: _coconut.typing.Sequence[Header]  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fields,) = _coconut.data_field_getters(1)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fields',))  #133 (line in Coconut source)


if TYPE_CHECKING:  #128 (line in Coconut source)
    AnyNextTrailersMaker: _coconut.typing.TypeAlias = NextTrailersMaker | Trailers  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    _coconut_union_AnyNextTrailersMaker.__union_variants__ = (NextTrailersMaker, Trailers)  #128 (line in Coconut source)
    _coconut_union_AnyNextTrailersMaker.__union__ = _coconut_union_AnyNextTrailersMaker  #128 (line in Coconut source)
    AnyNextTrailersMaker = _coconut_union_AnyNextTrailersMaker  #128 (line in Coconut source)

if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def defaultTrailersMaker(piece: Maybe[bytes]) -> IO[AnyNextTrailersMaker]:  #136 (line in Coconut source)
        """
    defaultTrailersMaker :: TrailersMaker
    -- no trailers
    """  #136 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #142 (line in Coconut source)
        if _coconut.is_instance(piece, _coconut_case_instance_0):  #142 (line in Coconut source)
            return IO.__pure__(Trailers([]))  #142 (line in Coconut source)
        return IO.__pure__(NextTrailersMaker(defaultTrailersMaker))  #143 (line in Coconut source)


else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('1 piece', {"piece": 'Maybe[bytes]', "return": 'IO[AnyNextTrailersMaker]'})  #136 (line in Coconut source)
    def defaultTrailersMaker(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """
    defaultTrailersMaker :: TrailersMaker
    -- no trailers
    """  #136 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        if not _coconut_match_check_0:  #142 (line in Coconut source)
            if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #142 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_0 = True  #142 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #142 (line in Coconut source)
                        _coconut_match_check_0 = None  #142 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Nothing, 'Nothing', 0, ())  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(Trailers([]))  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #143 (line in Coconut source)
            if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_match_check_0:  #143 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(NextTrailersMaker(defaultTrailersMaker))  #143 (line in Coconut source)



        if not _coconut_match_check_0:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def defaultTrailersMaker', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #136 (line in Coconut source)




class InpObj(_coconut.NamedTuple("InpObj", [("inpObjHeaders", 'TokenHeaderTable'), ("inpObjBodySize", 'Maybe[int]'), ("inpObjBody", 'IO[(_coconut.typing.Tuple[bytes, bool])]'), ("inpObjTrailers", 'IORef[Maybe[TokenHeaderTable]]')])):  #146 (line in Coconut source)
    """
    data InpObj = InpObj {
        inpObjHeaders :: TokenHeaderTable,
        inpObjBodySize :: Maybe Int,
        inpObjBody :: IO (ByteString, Bool),    -- the next piece, and whether it's the last
        inpObjTrailers :: IORef (Maybe TokenHeaderTable)
    }
    -- a request or a response that's received
    """  #160 (line in Coconut source)

    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('inpObjHeaders', 'inpObjBodySize', 'inpObjBody', 'inpObjTrailers')  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        inpObjHeaders: TokenHeaderTable  #146 (line in Coconut source)
        inpObjBodySize: Maybe[int]  #146 (line in Coconut source)
        inpObjBody: IO[(_coconut.typing.Tuple[bytes, bool])]  #146 (line in Coconut source)
        inpObjTrailers: IORef[Maybe[TokenHeaderTable]]  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inpObjHeaders, inpObjBodySize, inpObjBody, inpObjTrailers,) = _coconut.data_field_getters(4)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)

    @_coconut_tco  #162 (line in Coconut source)
    def __show__(self) -> str:  #162 (line in Coconut source)
        return _coconut_tail_call_of(show)(self.inpObjHeaders[0])  #162 (line in Coconut source)


    #: -- (an STM that never gives up)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inpObjHeaders', 'inpObjBodySize', 'inpObjBody', 'inpObjTrailers'))  #162 (line in Coconut source)

_never: STM[T.Any] = STM.__empty__()  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)


class OutObj(_coconut.NamedTuple("OutObj", [("outObjHeaders", '_coconut.typing.Sequence[Header]'), ("outObjBody", 'OutBody'), ("outObjTrailers", 'TrailersMaker'), ("outObjGiveUp", 'STM[T.Any]')])):  #169 (line in Coconut source)
    """
    data OutObj = OutObj {
        outObjHeaders :: [Header],
        outObjBody :: OutBody,
        outObjTrailers :: TrailersMaker,
        outObjGiveUp :: STM ()      -- retries, until nobody wants it any more
    }
    -- a request or a response to send
    """  #183 (line in Coconut source)

    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('outObjHeaders', 'outObjBody', 'outObjTrailers', 'outObjGiveUp')  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        outObjHeaders: _coconut.typing.Sequence[Header]  #169 (line in Coconut source)
        outObjBody: OutBody  #169 (line in Coconut source)
        outObjTrailers: TrailersMaker  #169 (line in Coconut source)
        outObjGiveUp: STM[T.Any]  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outObjHeaders, outObjBody, outObjTrailers, outObjGiveUp,) = _coconut.data_field_getters(4)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    def __new__(cls,  #169 (line in Coconut source)
        outObjHeaders: _coconut.typing.Sequence[Header],  #170 (line in Coconut source)
        outObjBody: OutBody,  #171 (line in Coconut source)
        outObjTrailers: TrailersMaker=defaultTrailersMaker,  #172 (line in Coconut source)
        outObjGiveUp: STM[T.Any]=_never):  #173 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outObjHeaders, outObjBody, outObjTrailers, outObjGiveUp))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #169 (line in Coconut source)
        _field_defaults = {"outObjTrailers": __new__.__defaults__[0], "outObjGiveUp": __new__.__defaults__[1]}  #169 (line in Coconut source)

    @_coconut_tco  #185 (line in Coconut source)
    def __show__(self) -> str:  #185 (line in Coconut source)
        return _coconut_tail_call_of(show)(self.outObjHeaders)  #185 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outObjHeaders', 'outObjBody', 'outObjTrailers', 'outObjGiveUp'))  #185 (line in Coconut source)

__all__ = [  #188 (line in Coconut source)
    "AnyNextTrailersMaker",  #189 (line in Coconut source)
    "Authority",  #190 (line in Coconut source)
    "ByteCount",  #191 (line in Coconut source)
    "Closer",  #192 (line in Coconut source)
    "defaultPositionReadMaker",  #193 (line in Coconut source)
    "defaultTrailersMaker",  #194 (line in Coconut source)
    "FileOffset",  #195 (line in Coconut source)
    "FileSpec",  #196 (line in Coconut source)
    "InpObj",  #197 (line in Coconut source)
    "NextTrailersMaker",  #198 (line in Coconut source)
    "OutBody",  #199 (line in Coconut source)
    "OutBodyBuilder",  #200 (line in Coconut source)
    "OutBodyFile",  #201 (line in Coconut source)
    "OutBodyIface",  #202 (line in Coconut source)
    "OutBodyNone",  #203 (line in Coconut source)
    "OutBodyStreaming",  #204 (line in Coconut source)
    "OutBodyStreamingIface",  #205 (line in Coconut source)
    "OutObj",  #206 (line in Coconut source)
    "Path",  #207 (line in Coconut source)
    "PositionRead",  #208 (line in Coconut source)
    "PositionReadMaker",  #209 (line in Coconut source)
    "Refresher",  #210 (line in Coconut source)
    "Scheme",  #211 (line in Coconut source)
    "Sentinel",  #212 (line in Coconut source)
    "StreamCancelled",  #213 (line in Coconut source)
    "StreamOutOfScope",  #214 (line in Coconut source)
    "StreamPushedFinal",  #215 (line in Coconut source)
    "StreamTerminated",  #216 (line in Coconut source)
    "Trailers",  #217 (line in Coconut source)
    "TrailersMaker"]  #218 (line in Coconut source)
