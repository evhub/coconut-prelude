#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x28d0b474

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Servant/Multipart/API.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.Multipart.API: forms with files in an API, and what's in them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import collections.abc as _abc  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.foldable import traverse  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import InternalState  #13 (line in Coconut source)
from prelude.Data.Conduit import yield_  #14 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceFile  #15 (line in Coconut source)
from prelude.Network.Wai.Parse import BackEnd  #16 (line in Coconut source)
from prelude.Network.Wai.Parse import lbsBackEnd  #16 (line in Coconut source)
from prelude.Network.Wai.Parse import tempFileBackEndOpts  #16 (line in Coconut source)
from prelude.Servant.API.Internal import Combinator  #17 (line in Coconut source)
from prelude.Servant.API.Modifiers import Modifiers  #18 (line in Coconut source)
from prelude.System.Directory import getTemporaryDirectory  #19 (line in Coconut source)
from prelude.typevars import TypeForm  #20 (line in Coconut source)
from prelude.util import field_defaults  #21 (line in Coconut source)
from prelude.util import field_types  #21 (line in Coconut source)
from prelude.util import type_parts  #21 (line in Coconut source)
from prelude.Web.FormUrlEncoded import Form  #22 (line in Coconut source)
from prelude.Web.FormUrlEncoded import toForm  #22 (line in Coconut source)
from prelude.Web.FormUrlEncoded import _from_values  #22 (line in Coconut source)
from prelude.Web.HttpApiData import parseQueryParam  #23 (line in Coconut source)

# Forms:


class Mem():  #28 (line in Coconut source)
    """
    data Mem
    -- files are kept in memory: their fdPayload is bytes
    --
    -- For another way to keep files, write a class with these methods: what the
    --  default options are, what does it (a BackEnd of Network.Wai.Parse, given
    --  the options and where to register what's to be cleaned up after the
    --  response), and for clients, a conduit of what's in a file.
    """  #37 (line in Coconut source)

    @staticmethod  #39 (line in Coconut source)
    def __defaultBackendOptions__() -> Unit:  #40 (line in Coconut source)
        return ()  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    def __backend__(_options: T.Any, _state: InternalState) -> BackEnd[bytes]:  #43 (line in Coconut source)
        return lbsBackEnd  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def __loadFile__(payload: bytes) -> T.Any:  #47 (line in Coconut source)
        return _coconut_tail_call_of(yield_)(payload)  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #47 (line in Coconut source)

class TmpBackendOptions(_coconut.NamedTuple("TmpBackendOptions", [("getTmpDir", 'IO[str]'), ("filenamePat", 'str')])):  #50 (line in Coconut source)
    """
    data TmpBackendOptions = TmpBackendOptions {getTmpDir :: IO FilePath, filenamePat :: String}
    -- where temporary files go, and how their names end
    """  #57 (line in Coconut source)


    #: defaultTmpBackendOptions :: TmpBackendOptions
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('getTmpDir', 'filenamePat')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        getTmpDir: IO[str]  #50 (line in Coconut source)
        filenamePat: str  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getTmpDir, filenamePat,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    def __new__(cls,  #50 (line in Coconut source)
        getTmpDir: IO[str]=getTemporaryDirectory,  #51 (line in Coconut source)
        filenamePat: str="servant-multipart.buf"):  #52 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getTmpDir, filenamePat))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #50 (line in Coconut source)
        _field_defaults = {"getTmpDir": __new__.__defaults__[0], "filenamePat": __new__.__defaults__[1]}  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getTmpDir', 'filenamePat'))  #50 (line in Coconut source)

defaultTmpBackendOptions: TmpBackendOptions = TmpBackendOptions()  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


class Tmp():  #64 (line in Coconut source)
    """
    data Tmp
    -- files are saved in temporary ones, which are deleted after the response:
    --  their fdPayload is a path
    """  #69 (line in Coconut source)

    @staticmethod  #71 (line in Coconut source)
    def __defaultBackendOptions__() -> TmpBackendOptions:  #72 (line in Coconut source)
        return defaultTmpBackendOptions  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __backend__(options: TmpBackendOptions, state: InternalState) -> BackEnd[str]:  #75 (line in Coconut source)
        return _coconut_partial(tempFileBackEndOpts, options.getTmpDir, options.filenamePat, state)  #76 (line in Coconut source)


    @staticmethod  #78 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def __loadFile__(payload: str) -> T.Any:  #79 (line in Coconut source)
        return _coconut_tail_call_of(sourceFile)(payload)  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #79 (line in Coconut source)

class Input(_coconut.NamedTuple("Input", [("iName", 'str'), ("iValue", 'str')])):  #82 (line in Coconut source)
    """
    data Input = Input {iName :: Text, iValue :: Text}
    -- anything in a form that isn't a file
    """  #86 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('iName', 'iValue')  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        iName: str  #82 (line in Coconut source)
        iValue: str  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (iName, iValue,) = _coconut.data_field_getters(2)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    __record_syntax__ = True  #87 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('iName', 'iValue'))  #87 (line in Coconut source)

_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #90 (line in Coconut source)
if TYPE_CHECKING:  #90 (line in Coconut source)
    class _coconut_data_fields_FileData(_coconut.typing.Tuple['str', 'str', 'str', '_coconut_typevar_P_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #90 (line in Coconut source)
        __match_args__ = ('fdInputName', 'fdFileName', 'fdFileCType', 'fdPayload')  #90 (line in Coconut source)
        def __new__(cls, fdInputName: 'str', fdFileName: 'str', fdFileCType: 'str', fdPayload: '_coconut_typevar_P_0'):  #90 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #90 (line in Coconut source)
        @_coconut.property  #90 (line in Coconut source)
        def fdInputName(self) -> 'str':  #90 (line in Coconut source)
            raise _coconut.NotImplementedError()  #90 (line in Coconut source)
        @_coconut.property  #90 (line in Coconut source)
        def fdFileName(self) -> 'str':  #90 (line in Coconut source)
            raise _coconut.NotImplementedError()  #90 (line in Coconut source)
        @_coconut.property  #90 (line in Coconut source)
        def fdFileCType(self) -> 'str':  #90 (line in Coconut source)
            raise _coconut.NotImplementedError()  #90 (line in Coconut source)
        @_coconut.property  #90 (line in Coconut source)
        def fdPayload(self) -> '_coconut_typevar_P_0':  #90 (line in Coconut source)
            raise _coconut.NotImplementedError()  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    class _coconut_data_fields_FileData(_coconut.NamedTuple("FileData", [("fdInputName", 'str'), ("fdFileName", 'str'), ("fdFileCType", 'str'), ("fdPayload", '_coconut_typevar_P_0')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #90 (line in Coconut source)
        __slots__ = ()  #90 (line in Coconut source)
class FileData(_coconut_data_fields_FileData[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #90 (line in Coconut source)
    """
    data FileData tag = FileData
        {fdInputName :: Text, fdFileName :: Text, fdFileCType :: Text, fdPayload :: MultipartResult tag}
    -- a file: what the form calls it, what it was called where it's from (don't
    --  use that as a path), its type, and what's in it, or for Tmp, where it is
    """  #96 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('fdInputName', 'fdFileName', 'fdFileCType', 'fdPayload')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        fdInputName: str  #90 (line in Coconut source)
        fdFileName: str  #90 (line in Coconut source)
        fdFileCType: str  #90 (line in Coconut source)
        fdPayload: _coconut_typevar_P_0  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fdInputName, fdFileName, fdFileCType, fdPayload,) = _coconut.data_field_getters(4)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    __record_syntax__ = True  #97 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fdInputName', 'fdFileName', 'fdFileCType', 'fdPayload'))  #97 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #106 (line in Coconut source)
if TYPE_CHECKING:  #100 (line in Coconut source)
    class _coconut_data_fields_MultipartData(_coconut.typing.Tuple['_coconut.typing.Sequence[Input]', '_coconut.typing.Sequence[FileData[_coconut_typevar_P_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_1]):  #100 (line in Coconut source)
        __match_args__ = ('inputs', 'files')  #100 (line in Coconut source)
        def __new__(cls, inputs: '_coconut.typing.Sequence[Input]', files: '_coconut.typing.Sequence[FileData[_coconut_typevar_P_1]]'):  #100 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #100 (line in Coconut source)
        @_coconut.property  #100 (line in Coconut source)
        def inputs(self) -> '_coconut.typing.Sequence[Input]':  #100 (line in Coconut source)
            raise _coconut.NotImplementedError()  #100 (line in Coconut source)
        @_coconut.property  #100 (line in Coconut source)
        def files(self) -> '_coconut.typing.Sequence[FileData[_coconut_typevar_P_1]]':  #100 (line in Coconut source)
            raise _coconut.NotImplementedError()  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    class _coconut_data_fields_MultipartData(_coconut.NamedTuple("MultipartData", [("inputs", '_coconut.typing.Sequence[Input]'), ("files", '_coconut.typing.Sequence[FileData[_coconut_typevar_P_1]]')]), _coconut.typing.Generic[_coconut_typevar_P_1]):  #100 (line in Coconut source)
        __slots__ = ()  #100 (line in Coconut source)
class MultipartData(_coconut_data_fields_MultipartData[_coconut_typevar_P_1], _coconut.typing.Generic[_coconut_typevar_P_1]):  #100 (line in Coconut source)
    """
    data MultipartData tag = MultipartData {inputs :: [Input], files :: [FileData tag]}
    """  #103 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('inputs', 'files')  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        inputs: _coconut.typing.Sequence[Input]  #100 (line in Coconut source)
        files: _coconut.typing.Sequence[FileData[_coconut_typevar_P_1]]  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputs, files,) = _coconut.data_field_getters(2)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    __record_syntax__ = True  #104 (line in Coconut source)

    def __mappend__(self, other: MultipartData[_coconut_typevar_Q_0]) -> MultipartData[_coconut.Union[_coconut_typevar_P_1, _coconut_typevar_Q_0]]:  #106 (line in Coconut source)
        return MultipartData([*self.inputs, *other.inputs], [*self.files, *other.files])  #107 (line in Coconut source)


    @staticmethod  #109 (line in Coconut source)
    def __mempty__() -> MultipartData[T.Any]:  #110 (line in Coconut source)
        return MultipartData([], [])  #110 (line in Coconut source)


    # What's in them:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputs', 'files'))  #110 (line in Coconut source)

def lookupAllInputs(name: str, form: MultipartData[T.Any]) -> T.List[str]:  #116 (line in Coconut source)
    """
    lookupAllInputs :: Text -> MultipartData tag -> [Text]
    """  #119 (line in Coconut source)
    return [x.iValue for x in form.inputs if x.iName == name]  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupAllInputs)  #116 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #123 (line in Coconut source)

def lookupAllFiles(name: str, form: MultipartData[_coconut_typevar_P_2]) -> T.List[FileData[_coconut_typevar_P_2]]:  #123 (line in Coconut source)
    """
    lookupAllFiles :: Text -> MultipartData tag -> [FileData tag]
    """  #126 (line in Coconut source)
    return [x for x in form.files if x.fdInputName == name]  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupAllFiles)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def lookupInput(name: str, form: MultipartData[T.Any]) -> Either[str, str]:  #130 (line in Coconut source)
    """
    lookupInput :: Text -> MultipartData tag -> Either String Text
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(_first)(f"Field {name} not found", lookupAllInputs(name, form))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupInput)  #130 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def lookupFile(name: str, form: MultipartData[_coconut_typevar_P_3]) -> Either[str, FileData[_coconut_typevar_P_3]]:  #137 (line in Coconut source)
    """
    lookupFile :: Text -> MultipartData tag -> Either String (FileData tag)
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(_first)(f"File {name} not found", lookupAllFiles(name, form))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupFile)  #137 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def _first(missing: str, found: T.List[_coconut_typevar_A_0]) -> Either[str, _coconut_typevar_A_0]:  #144 (line in Coconut source)
    if found:  #145 (line in Coconut source)
        return _coconut_tail_call_of(Right)(found[0])  #145 (line in Coconut source)
    return _coconut_tail_call_of(Left)(missing)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #144 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def lookupInputAs(  #148 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_1],  #149 (line in Coconut source)
    name: str,  #150 (line in Coconut source)
    form: MultipartData[T.Any]  #151 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_1]:  #152 (line in Coconut source)
    """
    lookupInputAs :: FromHttpApiData a => Text -> MultipartData tag -> Either String a
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(lookupInput(name, form).__bind__)(_coconut_partial(parseQueryParam, tp))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupInputAs)  #148 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def lookupAllInputsAs(  #159 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_2],  #160 (line in Coconut source)
    name: str,  #161 (line in Coconut source)
    form: MultipartData[T.Any]  #162 (line in Coconut source)
    ) -> Either[str, _coconut.typing.Sequence[_coconut_typevar_A_2]]:  #163 (line in Coconut source)
    """
    lookupAllInputsAs :: FromHttpApiData a => Text -> MultipartData tag -> Either String [a]
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_all_right)([parseQueryParam(tp, x) for x in lookupAllInputs(name, form)])  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupAllInputsAs)  #159 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _all_right(results: _coconut.typing.Sequence[Either[str, T.Any]]) -> Either[str, T.Any]:  #170 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(  #170 (line in Coconut source)
        traverse(ident, results), Right([]))  #171 (line in Coconut source)


# Types from them, and to them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_right)  #170 (line in Coconut source)


if TYPE_CHECKING:  #178 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    def fromMultipart(tp: TypeForm[_coconut_typevar_A_3], form: MultipartData[T.Any]) -> Either[str, _coconut_typevar_A_3]:  #178 (line in Coconut source)
        """
    fromMultipart :: FromMultipart tag a => MultipartData tag -> Either String a
    -- a data type's fields are looked up by their names: FileData for a file,
    --  lists for all of that name, Maybes for what needn't be there, and
    --  otherwise whatever a URL can have in it. For your own type, define a
    --  static __fromMultipart__(form, *args) method.
    """  #178 (line in Coconut source)

        return _from_multipart(*type_parts(tp), form)  #187 (line in Coconut source)


else:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    @_coconut_match_params('0 tp, form', {"form": 'MultipartData[T.Any]'})  #178 (line in Coconut source)
    def fromMultipart(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
        """
    fromMultipart :: FromMultipart tag a => MultipartData tag -> Either String a
    -- a data type's fields are looked up by their names: FileData for a file,
    --  lists for all of that name, Maybes for what needn't be there, and
    --  otherwise whatever a URL can have in it. For your own type, define a
    --  static __fromMultipart__(form, *args) method.
    """  #178 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #178 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
        if not _coconut_match_check_0:  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("form" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #187 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("form")  #187 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #187 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_1  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_0 = True  #187 (line in Coconut source)
            if _coconut_match_check_0:  #187 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #187 (line in Coconut source)
                form = _coconut_match_set_name_form  #187 (line in Coconut source)

                return _coconut_tail_call_of(_from_multipart)(*type_parts(tp), form)  #187 (line in Coconut source)



        if _coconut_match_check_0 is False:  #178 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromMultipart[A]', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)




if TYPE_CHECKING:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def _from_multipart(origin: T.Any, args: T.Tuple[T.Any, ...], form: MultipartData[T.Any]) -> Either[str, T.Any]:  #190 (line in Coconut source)

        _coconut_case_item_0 = origin  #196 (line in Coconut source)
        if _coconut.bool():  #196 (line in Coconut source)
            return Right(form)  #196 (line in Coconut source)
        _coconut_case_origin_0 = origin  #197 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__fromMultipart__"):  #201 (line in Coconut source)
            return method(_coconut_case_origin_0, "__fromMultipart__")(form, *args)  #202 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #203 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_1, "_fields"):  #203 (line in Coconut source)
            defaults = field_defaults(_coconut_case_origin_1)  #204 (line in Coconut source)
            present = {  #205 (line in Coconut source)
                *map(((lambda _coconut_obj: _coconut_obj.iName) if TYPE_CHECKING else _coconut.operator.attrgetter("iName")), form.inputs), *map(((lambda _coconut_obj: _coconut_obj.fdInputName) if TYPE_CHECKING else _coconut.operator.attrgetter("fdInputName")), form.files)}  #206 (line in Coconut source)
            return fmap(lambda fields: _coconut_case_origin_1(*fields), _all_right([  #208 (line in Coconut source)
                Right(defaults[name])  #209 (line in Coconut source)
                if name in defaults and name not in present  #210 (line in Coconut source)
                else _field(*type_parts(tp), tp, name, form)  #211 (line in Coconut source)
                for name, tp in field_types(_coconut_case_origin_1, args).items()]))  #212 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #214 (line in Coconut source)
        raise TypeError(  #215 (line in Coconut source)
            f"no FromMultipart instance for {getattr(_coconut_case_origin_2, '__name__', _coconut_case_origin_2)}")  #216 (line in Coconut source)


else:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    @_coconut_match_params('0 origin, args, form', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "form": 'MultipartData[T.Any]', "return": 'Either[str, T.Any]'})  #190 (line in Coconut source)
    def _from_multipart(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #190 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #190 (line in Coconut source)
        if not _coconut_match_check_1:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                if _coconut_match_args[0] == MultipartData:  #196 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #196 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_2  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_1 = True  #196 (line in Coconut source)
            if _coconut_match_check_1:  #196 (line in Coconut source)
                form = _coconut_match_set_name_form  #196 (line in Coconut source)

                return _coconut_tail_call_of(Right)(form)  #196 (line in Coconut source)

        if not _coconut_match_check_1:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #197 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #197 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #197 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_3  #197 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_4  #197 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_5  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_1 = True  #197 (line in Coconut source)
            if _coconut_match_check_1:  #197 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #197 (line in Coconut source)
                args = _coconut_match_set_name_args  #197 (line in Coconut source)
                form = _coconut_match_set_name_form  #197 (line in Coconut source)
                if (defines)(origin, "__fromMultipart__"):  #201 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromMultipart__"))(form, *args)  #202 (line in Coconut source)
                else:  #201 (line in Coconut source)
                    _coconut_match_check_1 = False  #197 (line in Coconut source)

        if not _coconut_match_check_1:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #203 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #203 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #203 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_6  #203 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_7  #203 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_8  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_1 = True  #203 (line in Coconut source)
            if _coconut_match_check_1:  #203 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #203 (line in Coconut source)
                args = _coconut_match_set_name_args  #203 (line in Coconut source)
                form = _coconut_match_set_name_form  #203 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #203 (line in Coconut source)

                    defaults = field_defaults(origin)  #204 (line in Coconut source)
                    present = {  #205 (line in Coconut source)
                        *map(((lambda _coconut_obj: _coconut_obj.iName) if TYPE_CHECKING else _coconut.operator.attrgetter("iName")), form.inputs), *map(((lambda _coconut_obj: _coconut_obj.fdInputName) if TYPE_CHECKING else _coconut.operator.attrgetter("fdInputName")), form.files)}  #206 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(lambda fields: origin(*fields), _all_right([  #208 (line in Coconut source)
                        Right(defaults[name])  #209 (line in Coconut source)
                        if name in defaults and name not in present  #210 (line in Coconut source)
                        else _field(*type_parts(tp), tp, name, form)  #211 (line in Coconut source)
                        for name, tp in field_types(origin, args).items()]))  #212 (line in Coconut source)
                else:  #203 (line in Coconut source)
                    _coconut_match_check_1 = False  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_1 = True  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #214 (line in Coconut source)

                raise TypeError(  #215 (line in Coconut source)
                    f"no FromMultipart instance for {getattr(origin, '__name__', origin)}")  #216 (line in Coconut source)



        if _coconut_match_check_1 is False:  #190 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_multipart', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)




def _is_file(tp: T.Any) -> bool:  #220 (line in Coconut source)
    return type_parts(tp)[0] is FileData  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_file)  #220 (line in Coconut source)


if TYPE_CHECKING:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    def _field(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, name: str, form: MultipartData[T.Any]) -> Either[str, T.Any]:  #223 (line in Coconut source)
        """What a form has for a field of a type."""  #223 (line in Coconut source)

        _coconut_case_item_1 = origin  #232 (line in Coconut source)
        if _coconut.bool():  #232 (line in Coconut source)
            return lookupFile(name, form)  #232 (line in Coconut source)
        _coconut_case_origin_3 = origin  #233 (line in Coconut source)
        if _coconut_case_origin_3 in (Maybe, Just) and _is_file(args[0]):  #239 (line in Coconut source)
            return Right(_perhaps(lookupAllFiles(name, form)))  #240 (line in Coconut source)
        _coconut_case_item_2 = origin  #241 (line in Coconut source)
        if _coconut.bool():  #241 (line in Coconut source)
            if any(map(_is_file, args)):  #241 (line in Coconut source)
                return Right(next(iter(lookupAllFiles(name, form)), None))  #242 (line in Coconut source)
        _coconut_case_origin_4 = origin  #243 (line in Coconut source)
        if _coconut_case_origin_4 in (list, _abc.Sequence, _abc.Iterable) and _is_file(args[0]):  #249 (line in Coconut source)
            return Right(lookupAllFiles(name, form))  #250 (line in Coconut source)
        pairs = [(name, x) for x in lookupAllInputs(name, form)]  #252 (line in Coconut source)
        # (said as it is for a file, or by lookupInput)
        return (  #254 (line in Coconut source)
            lookupInput(name, form)  #255 (line in Coconut source)
            if not pairs and _is_needed(origin, args)  #256 (line in Coconut source)
            else _from_values(origin, args, tp, name, Form.fromList(pairs)))  #257 (line in Coconut source)


else:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, name, form', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "name": 'str', "form": 'MultipartData[T.Any]', "return": 'Either[str, T.Any]'})  #223 (line in Coconut source)
    def _field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)
        """What a form has for a field of a type."""  #223 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #223 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #223 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #223 (line in Coconut source)
        if not _coconut_match_check_2:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                if _coconut_match_args[0] == FileData:  #232 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #232 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #232 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_9  #232 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_10  #232 (line in Coconut source)
                    if not _coconut_match_kwargs:  #232 (line in Coconut source)
                        _coconut_match_check_2 = True  #232 (line in Coconut source)
            if _coconut_match_check_2:  #232 (line in Coconut source)
                name = _coconut_match_set_name_name  #232 (line in Coconut source)
                form = _coconut_match_set_name_form  #232 (line in Coconut source)

                return _coconut_tail_call_of(lookupFile)(name, form)  #232 (line in Coconut source)

        if not _coconut_match_check_2:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #233 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #233 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #233 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #233 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_11  #233 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_12  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_2 = True  #233 (line in Coconut source)
            if _coconut_match_check_2:  #233 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #233 (line in Coconut source)
                args = _coconut_match_set_name_args  #233 (line in Coconut source)
                name = _coconut_match_set_name_name  #233 (line in Coconut source)
                form = _coconut_match_set_name_form  #233 (line in Coconut source)
                if origin in (Maybe, Just) and _is_file(args[0]):  #239 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_perhaps(lookupAllFiles(name, form)))  #240 (line in Coconut source)
                else:  #239 (line in Coconut source)
                    _coconut_match_check_2 = False  #233 (line in Coconut source)

        if not _coconut_match_check_2:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #241 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #241 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #241 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #241 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13  #241 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_14  #241 (line in Coconut source)
                    if not _coconut_match_kwargs:  #241 (line in Coconut source)
                        _coconut_match_check_2 = True  #241 (line in Coconut source)
            if _coconut_match_check_2:  #241 (line in Coconut source)
                args = _coconut_match_set_name_args  #241 (line in Coconut source)
                name = _coconut_match_set_name_name  #241 (line in Coconut source)
                form = _coconut_match_set_name_form  #241 (line in Coconut source)
                if any(map(_is_file, args)):  #241 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(next(iter(lookupAllFiles(name, form)), None))  #242 (line in Coconut source)
                else:  #241 (line in Coconut source)
                    _coconut_match_check_2 = False  #241 (line in Coconut source)

        if not _coconut_match_check_2:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #243 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #243 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #243 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #243 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_15  #243 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_16  #243 (line in Coconut source)
                if not _coconut_match_kwargs:  #243 (line in Coconut source)
                    _coconut_match_check_2 = True  #243 (line in Coconut source)
            if _coconut_match_check_2:  #243 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #243 (line in Coconut source)
                args = _coconut_match_set_name_args  #243 (line in Coconut source)
                name = _coconut_match_set_name_name  #243 (line in Coconut source)
                form = _coconut_match_set_name_form  #243 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable) and _is_file(args[0]):  #249 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(lookupAllFiles(name, form))  #250 (line in Coconut source)
                else:  #249 (line in Coconut source)
                    _coconut_match_check_2 = False  #243 (line in Coconut source)

        if not _coconut_match_check_2:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #251 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #251 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #251 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #251 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #251 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_17  #251 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_18  #251 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_19  #251 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_20  #251 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_21  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_2 = True  #251 (line in Coconut source)
            if _coconut_match_check_2:  #251 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #251 (line in Coconut source)
                args = _coconut_match_set_name_args  #251 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #251 (line in Coconut source)
                name = _coconut_match_set_name_name  #251 (line in Coconut source)
                form = _coconut_match_set_name_form  #251 (line in Coconut source)

                pairs = [(name, x) for x in lookupAllInputs(name, form)]  #252 (line in Coconut source)

                if not pairs and _is_needed(origin, args):  #256 (line in Coconut source)
                    return _coconut_tail_call_of(lookupInput)(name, form)  #255 (line in Coconut source)
                return _coconut_tail_call_of(_from_values)(origin, args, tp, name, Form.fromList(pairs))  #257 (line in Coconut source)



        if _coconut_match_check_2 is False:  #223 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _field', _coconut_match_args, _coconut_match_kwargs)  #223 (line in Coconut source)




@_coconut_tco  #261 (line in Coconut source)
def _perhaps(found: _coconut.typing.Sequence[T.Any]) -> Maybe[T.Any]:  #261 (line in Coconut source)
    if found:  #261 (line in Coconut source)
        return _coconut_tail_call_of(Just)(found[0])  #261 (line in Coconut source)
    return nothing  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_perhaps)  #261 (line in Coconut source)


def _is_needed(origin: T.Any, args: T.Tuple[T.Any, ...]) -> bool:  #264 (line in Coconut source)
    return not (origin in (Maybe, Just, list, _abc.Sequence, _abc.Iterable)  #265 (line in Coconut source)
        or origin is T.Union and type(None) in args)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_needed)  #264 (line in Coconut source)


if TYPE_CHECKING:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    def toMultipart(x: T.Any) -> MultipartData[T.Any]:  #270 (line in Coconut source)
        """
    toMultipart :: ToMultipart tag a => a -> MultipartData tag
    -- the other way: each field by its name, and files by the name of the field
    --  that they're in. For your own type, define __toMultipart__(self).
    """  #270 (line in Coconut source)

        if _coconut.isinstance(x, MultipartData):  #277 (line in Coconut source)
            form = x  #277 (line in Coconut source)
            return form  #277 (line in Coconut source)
        _coconut_case_x_0 = x  #278 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toMultipart__"):  #278 (line in Coconut source)
            return method(_coconut_case_x_0, "__toMultipart__")()  #278 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #279 (line in Coconut source)
        if (hasattr)(_coconut_case_x_1, "_fields"):  #279 (line in Coconut source)
            files = [  #280 (line in Coconut source)
                file._replace(fdInputName=name)  #281 (line in Coconut source)
                for name in _coconut_case_x_1._fields for file in _files_of(getattr(_coconut_case_x_1, name))]  #282 (line in Coconut source)
            others = {  #284 (line in Coconut source)
                name: getattr(_coconut_case_x_1, name)  #285 (line in Coconut source)
                for name in _coconut_case_x_1._fields if not _files_of(getattr(_coconut_case_x_1, name))}  #286 (line in Coconut source)
            return MultipartData([  #288 (line in Coconut source)
                    Input(name, value)  #290 (line in Coconut source)
                    for name, field in others.items()  #291 (line in Coconut source)
                    for value in toForm({name: _listed(field)}).unForm.get(name, [])],  #292 (line in Coconut source)
                files)  #294 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #296 (line in Coconut source)
        raise TypeError(f"no ToMultipart instance for {type(_coconut_case_x_2).__name__}")  #297 (line in Coconut source)


else:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'MultipartData[T.Any]'})  #270 (line in Coconut source)
    def toMultipart(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
        """
    toMultipart :: ToMultipart tag a => a -> MultipartData tag
    -- the other way: each field by its name, and files by the name of the field
    --  that they're in. For your own type, define __toMultipart__(self).
    """  #270 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #270 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #270 (line in Coconut source)
        if not _coconut_match_check_3:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("form" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("form")  #277 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_22, MultipartData):  #277 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_22  #277 (line in Coconut source)
                    if not _coconut_match_kwargs:  #277 (line in Coconut source)
                        _coconut_match_check_3 = True  #277 (line in Coconut source)
            if _coconut_match_check_3:  #277 (line in Coconut source)
                form = _coconut_match_set_name_form  #277 (line in Coconut source)

                return form  #277 (line in Coconut source)

        if not _coconut_match_check_3:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #278 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #278 (line in Coconut source)
                if not _coconut_match_kwargs:  #278 (line in Coconut source)
                    _coconut_match_check_3 = True  #278 (line in Coconut source)
            if _coconut_match_check_3:  #278 (line in Coconut source)
                x = _coconut_match_set_name_x  #278 (line in Coconut source)
                if (defines)(x, "__toMultipart__"):  #278 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toMultipart__"))()  #278 (line in Coconut source)
                else:  #278 (line in Coconut source)
                    _coconut_match_check_3 = False  #278 (line in Coconut source)

        if not _coconut_match_check_3:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #279 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #279 (line in Coconut source)
                if not _coconut_match_kwargs:  #279 (line in Coconut source)
                    _coconut_match_check_3 = True  #279 (line in Coconut source)
            if _coconut_match_check_3:  #279 (line in Coconut source)
                x = _coconut_match_set_name_x  #279 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #279 (line in Coconut source)

                    files = [  #280 (line in Coconut source)
                        file._replace(fdInputName=name)  #281 (line in Coconut source)
                        for name in x._fields for file in _files_of(getattr(x, name))]  #282 (line in Coconut source)
                    others = {  #284 (line in Coconut source)
                        name: getattr(x, name)  #285 (line in Coconut source)
                        for name in x._fields if not _files_of(getattr(x, name))}  #286 (line in Coconut source)
                    return MultipartData([  #288 (line in Coconut source)
                            Input(name, value)  #290 (line in Coconut source)
                            for name, field in others.items()  #291 (line in Coconut source)
                            for value in toForm({name: _listed(field)}).unForm.get(name, [])],  #292 (line in Coconut source)
                        files)  #294 (line in Coconut source)
                else:  #279 (line in Coconut source)
                    _coconut_match_check_3 = False  #279 (line in Coconut source)

        if not _coconut_match_check_3:  #296 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #296 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #296 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #296 (line in Coconut source)
                if not _coconut_match_kwargs:  #296 (line in Coconut source)
                    _coconut_match_check_3 = True  #296 (line in Coconut source)
            if _coconut_match_check_3:  #296 (line in Coconut source)
                x = _coconut_match_set_name_x  #296 (line in Coconut source)

                raise TypeError(f"no ToMultipart instance for {type(x).__name__}")  #297 (line in Coconut source)



        if _coconut_match_check_3 is False:  #270 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toMultipart', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)




if TYPE_CHECKING:  #300 (line in Coconut source)
    def _files_of(field: T.Any) -> T.List[FileData[T.Any]]:  #300 (line in Coconut source)
        """The files that a field has, if that's what it holds."""  #300 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
        if _coconut.isinstance(field, FileData):  #303 (line in Coconut source)
            _coconut_case_file_0 = field  #303 (line in Coconut source)
            return [_coconut_case_file_0,]  #303 (line in Coconut source)
        if _coconut.isinstance(field, Just) and _coconut.bool():  #304 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(field))[0]  #304 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, FileData)  #304 (line in Coconut source)
            _coconut_case_file_1 = _coconut_case_item_3  #304 (line in Coconut source)
            return [_coconut_case_file_1,]  #304 (line in Coconut source)
        files = _coconut_sentinel  #305 (line in Coconut source)
        if type(files) in (list, tuple) and all(map(_coconut_complex_partial(isinstance, {1: FileData}, 2, ()), files)):  #307 (line in Coconut source)
            return list(files)  #309 (line in Coconut source)
        return []  #310 (line in Coconut source)


else:  #300 (line in Coconut source)
    @_coconut_match_params('1 field', {"field": 'T.Any', "return": 'T.List[FileData[T.Any]]'})  #300 (line in Coconut source)
    def _files_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)
        """The files that a field has, if that's what it holds."""  #300 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #300 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #300 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #300 (line in Coconut source)
        if not _coconut_match_check_4:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("file" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("file")  #303 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_26, FileData):  #303 (line in Coconut source)
                    _coconut_match_set_name_file = _coconut_match_temp_26  #303 (line in Coconut source)
                    if not _coconut_match_kwargs:  #303 (line in Coconut source)
                        _coconut_match_check_4 = True  #303 (line in Coconut source)
            if _coconut_match_check_4:  #303 (line in Coconut source)
                file = _coconut_match_set_name_file  #303 (line in Coconut source)

                return [file,]  #303 (line in Coconut source)

        if not _coconut_match_check_4:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #304 (line in Coconut source)
            if _coconut_match_args_len == 1:  #304 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #304 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #304 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Just, 'Just', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
                    if (_coconut_match_temp_28 is not None) and ((_coconut.isinstance)(_coconut_match_temp_28[0], FileData)):  #304 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_28[0]  #304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #304 (line in Coconut source)
                            _coconut_match_check_4 = True  #304 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #304 (line in Coconut source)
                        _coconut_match_check_4 = None  #304 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_27, Just, 'Just', 1, ())  #304 (line in Coconut source)
            if _coconut_match_check_4:  #304 (line in Coconut source)
                file = _coconut_match_set_name_file  #304 (line in Coconut source)

                return [file,]  #304 (line in Coconut source)

        if not _coconut_match_check_4:  #305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("files" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("files")  #305 (line in Coconut source)
                _coconut_match_set_name_files = _coconut_match_temp_29  #305 (line in Coconut source)
                if not _coconut_match_kwargs:  #305 (line in Coconut source)
                    _coconut_match_check_4 = True  #305 (line in Coconut source)
            if _coconut_match_check_4:  #305 (line in Coconut source)
                files = _coconut_match_set_name_files  #305 (line in Coconut source)
                if type(files) in (list, tuple) and all(map(_coconut_complex_partial(isinstance, {1: FileData}, 2, ()), files)):  #307 (line in Coconut source)

                    return list(files)  #309 (line in Coconut source)
                else:  #307 (line in Coconut source)
                    _coconut_match_check_4 = False  #305 (line in Coconut source)

        if not _coconut_match_check_4:  #310 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                if not _coconut_match_kwargs:  #310 (line in Coconut source)
                    _coconut_match_check_4 = True  #310 (line in Coconut source)
            if _coconut_match_check_4:  #310 (line in Coconut source)

                return []  #310 (line in Coconut source)



        if not _coconut_match_check_4:  #300 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _files_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #300 (line in Coconut source)




if TYPE_CHECKING:  #313 (line in Coconut source)
    def _listed(field: T.Any) -> _coconut.typing.Iterable[T.Any]:  #313 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        if _coconut.isinstance(field, Just):  #315 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(field))[0]  #315 (line in Coconut source)
            return [_coconut_case_x_3,]  #315 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #316 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_0):  #316 (line in Coconut source)
            return []  #316 (line in Coconut source)
        if field is None:  #317 (line in Coconut source)
            return []  #317 (line in Coconut source)
        xs = field  #318 (line in Coconut source)
        if type(xs) in (list, tuple):  #318 (line in Coconut source)
            return xs  #318 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #319 (line in Coconut source)
        return [_coconut_case_x_4,]  #319 (line in Coconut source)


# In an API:


else:  #313 (line in Coconut source)
    @_coconut_match_params('1 field', {"field": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #313 (line in Coconut source)
    def _listed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #313 (line in Coconut source)
        if not _coconut_match_check_5:  #315 (line in Coconut source)
            if _coconut_match_args_len == 1:  #315 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #315 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #315 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_5 = True  #315 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #315 (line in Coconut source)
                        _coconut_match_check_5 = None  #315 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_30, Just, 'Just', 1, ())  #315 (line in Coconut source)
            if _coconut_match_check_5:  #315 (line in Coconut source)
                x = _coconut_match_set_name_x  #315 (line in Coconut source)

                return [x,]  #315 (line in Coconut source)

        if not _coconut_match_check_5:  #316 (line in Coconut source)
            if _coconut_match_args_len == 1:  #316 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #316 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_5 = True  #316 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #316 (line in Coconut source)
                        _coconut_match_check_5 = None  #316 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_32, Nothing, 'Nothing', 0, ())  #316 (line in Coconut source)
            if _coconut_match_check_5:  #316 (line in Coconut source)

                return []  #316 (line in Coconut source)

        if not _coconut_match_check_5:  #317 (line in Coconut source)
            if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                if _coconut_match_args[0] is None:  #317 (line in Coconut source)
                    if not _coconut_match_kwargs:  #317 (line in Coconut source)
                        _coconut_match_check_5 = True  #317 (line in Coconut source)
            if _coconut_match_check_5:  #317 (line in Coconut source)

                return []  #317 (line in Coconut source)

        if not _coconut_match_check_5:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #318 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #318 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_34  #318 (line in Coconut source)
                if not _coconut_match_kwargs:  #318 (line in Coconut source)
                    _coconut_match_check_5 = True  #318 (line in Coconut source)
            if _coconut_match_check_5:  #318 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #318 (line in Coconut source)
                if type(xs) in (list, tuple):  #318 (line in Coconut source)

                    return xs  #318 (line in Coconut source)
                else:  #318 (line in Coconut source)
                    _coconut_match_check_5 = False  #318 (line in Coconut source)

        if not _coconut_match_check_5:  #319 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #319 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #319 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #319 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  #319 (line in Coconut source)
                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                    _coconut_match_check_5 = True  #319 (line in Coconut source)
            if _coconut_match_check_5:  #319 (line in Coconut source)
                x = _coconut_match_set_name_x  #319 (line in Coconut source)

                return [x,]  #319 (line in Coconut source)






        if not _coconut_match_check_5:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _listed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_1)  #313 (line in Coconut source)




_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #325 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #325 (line in Coconut source)
if TYPE_CHECKING:  #325 (line in Coconut source)
    class _coconut_data_fields_MultipartFormOf(_coconut.typing.Tuple['Modifiers', 'T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_C_0]):  #325 (line in Coconut source)
        __match_args__ = ('mods', 'backend', 'formType')  #325 (line in Coconut source)
        def __new__(cls,  #325 (line in Coconut source)
            mods: 'Modifiers',  #326 (line in Coconut source)
            backend: 'T.Any',  #327 (line in Coconut source)
            formType: 'T.Any') -> 'MultipartFormOf[_coconut.typing.Any, _coconut.typing.Any]':  #328 (line in Coconut source)
            raise _coconut.NotImplementedError()  #325 (line in Coconut source)
        @_coconut.property  #325 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #325 (line in Coconut source)
            raise _coconut.NotImplementedError()  #325 (line in Coconut source)
        @_coconut.property  #325 (line in Coconut source)
        def backend(self) -> 'T.Any':  #325 (line in Coconut source)
            raise _coconut.NotImplementedError()  #325 (line in Coconut source)
        @_coconut.property  #325 (line in Coconut source)
        def formType(self) -> 'T.Any':  #325 (line in Coconut source)
            raise _coconut.NotImplementedError()  #325 (line in Coconut source)
else:  #325 (line in Coconut source)
    class _coconut_data_fields_MultipartFormOf(_coconut.NamedTuple("MultipartFormOf", [("mods", 'Modifiers'), ("backend", 'T.Any'), ("formType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_C_0]):  #325 (line in Coconut source)
        __slots__ = ()  #325 (line in Coconut source)
class MultipartFormOf(_coconut_data_fields_MultipartFormOf[_coconut_typevar_S_0, _coconut_typevar_C_0],  #325 (line in Coconut source)
    Combinator[_coconut_typevar_S_0, _coconut_typevar_C_0], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_C_0]):  #329 (line in Coconut source)
    """
    data MultipartForm' (mods :: [*]) tag a
    -- what a MultipartForm is
    """  #333 (line in Coconut source)


    __slots__ = ()  #325 (line in Coconut source)
    _coconut_is_data = True  #325 (line in Coconut source)
    __match_args__ = ('mods', 'backend', 'formType')  #325 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #325 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #325 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #325 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #325 (line in Coconut source)
    def __eq__(self, other):  #325 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #325 (line in Coconut source)
    def __hash__(self):  #325 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #325 (line in Coconut source)
    if not TYPE_CHECKING:  #325 (line in Coconut source)
        mods: Modifiers  #325 (line in Coconut source)
        backend: T.Any  #325 (line in Coconut source)
        formType: T.Any  #325 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #325 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #325 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #325 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #325 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #325 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #325 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, backend, formType,) = _coconut.data_field_getters(3)  #325 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #325 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #325 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #325 (line in Coconut source)
        __iter_getitem__ = None  #325 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'backend', 'formType'))  #325 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #336 (line in Coconut source)

def MultipartForm(  #336 (line in Coconut source)
    backend: T.Any,  #337 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_4]  #338 (line in Coconut source)
    ) -> MultipartFormOf[(_coconut.typing.Tuple[_coconut_typevar_A_4,]), (_coconut.typing.Tuple[_coconut_typevar_A_4,])]:  #339 (line in Coconut source)
    """
    type MultipartForm tag a = MultipartForm' '[] tag a
    -- a body that's a form, whose files go in memory (Mem) or temporary files
    --  (Tmp): "posts" / MultipartForm(Mem, Post_) / Post([JSON], int)
    """  #344 (line in Coconut source)
    return MultipartFormOf([], backend, tp)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(MultipartForm)  #336 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #348 (line in Coconut source)

def MultipartForm_(  #348 (line in Coconut source)
    mods: Modifiers,  #349 (line in Coconut source)
    backend: T.Any,  #350 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5]  #351 (line in Coconut source)
    ) -> MultipartFormOf[(_coconut.typing.Tuple[T.Any,]), (_coconut.typing.Tuple[_coconut_typevar_A_5,])]:  #352 (line in Coconut source)
    """
    data MultipartForm' (mods :: [*]) tag a
    -- with [Lenient], the server gets an Either[CheckError, A]
    """  #356 (line in Coconut source)
    return MultipartFormOf(mods, backend, tp)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(MultipartForm_)  #348 (line in Coconut source)


__all__ = [  #360 (line in Coconut source)
    "defaultTmpBackendOptions",  #361 (line in Coconut source)
    "FileData",  #362 (line in Coconut source)
    "fromMultipart",  #363 (line in Coconut source)
    "Input",  #364 (line in Coconut source)
    "lookupAllFiles",  #365 (line in Coconut source)
    "lookupAllInputs",  #366 (line in Coconut source)
    "lookupAllInputsAs",  #367 (line in Coconut source)
    "lookupFile",  #368 (line in Coconut source)
    "lookupInput",  #369 (line in Coconut source)
    "lookupInputAs",  #370 (line in Coconut source)
    "Mem",  #371 (line in Coconut source)
    "MultipartData",  #372 (line in Coconut source)
    "MultipartForm",  #373 (line in Coconut source)
    "MultipartForm_",  #374 (line in Coconut source)
    "MultipartFormOf",  #375 (line in Coconut source)
    "Tmp",  #376 (line in Coconut source)
    "TmpBackendOptions",  #377 (line in Coconut source)
    "toMultipart"]  #378 (line in Coconut source)
