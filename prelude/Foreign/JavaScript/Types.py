#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2c0e4149

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Foreign/JavaScript/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Foreign.JavaScript.Types (the threepenny-gui package): the settings of a
server, what it and a browser say to each other, and what's known about a
browser's window.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from collections import deque as _deque  #8 (line in Coconut source)

from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import readTQueue  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import TVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  #16 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #17 (line in Coconut source)
from prelude.Foreign.RemotePtr import Coupon  #18 (line in Coconut source)
from prelude.Foreign.RemotePtr import newVendor  #18 (line in Coconut source)
from prelude.Foreign.RemotePtr import RemotePtr  #18 (line in Coconut source)
from prelude.Foreign.RemotePtr import Vendor  #18 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #19 (line in Coconut source)
from prelude.System.IO import stderr  #19 (line in Coconut source)
from prelude.Web.Cookie import Cookies  #20 (line in Coconut source)


class _coconut_union_CallBufferMode(_coconut.union_base):  #23 (line in Coconut source)
    """
    data CallBufferMode
    -- when what runFunction does is sent to the browser: right away; when
    --  flushCallBuffer or callFunction is called; also after each event is
    --  dealt with; or only every 300 ms (as the others are too)
    """  #29 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoBuffering], _coconut.typing.Type[BufferRun], _coconut.typing.Type[FlushOften], _coconut.typing.Type[FlushPeriodically]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CallBufferMode]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('NoBuffering', 'BufferRun', 'FlushOften', 'FlushPeriodically')  #23 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CallBufferMode = _coconut.class_named(_coconut_py_str('CallBufferMode'))(_coconut_union_CallBufferMode)  #23 (line in Coconut source)
class NoBuffering(_coconut_union_CallBufferMode, _coconut.collections.namedtuple("NoBuffering", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class BufferRun(_coconut_union_CallBufferMode, _coconut.collections.namedtuple("BufferRun", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class FlushOften(_coconut_union_CallBufferMode, _coconut.collections.namedtuple("FlushOften", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class FlushPeriodically(_coconut_union_CallBufferMode, _coconut.collections.namedtuple("FlushPeriodically", ()), _coconut.union_variant):  #33 (line in Coconut source)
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    CallBufferMode: _coconut.typing.TypeAlias = NoBuffering | BufferRun | FlushOften | FlushPeriodically  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_CallBufferMode.__union_variants__ = (NoBuffering, BufferRun, FlushOften, FlushPeriodically)  #23 (line in Coconut source)
    _coconut_union_CallBufferMode.__union__ = _coconut_union_CallBufferMode  #23 (line in Coconut source)
    CallBufferMode = _coconut_union_CallBufferMode  #23 (line in Coconut source)

class ConfigSSL(_coconut.NamedTuple("ConfigSSL", [("jsSSLBind", 'str'), ("jsSSLCert", 'str'), ("jsSSLChainCert", 'bool'), ("jsSSLKey", 'str'), ("jsSSLPort", 'int')])):  #36 (line in Coconut source)
    """
    data ConfigSSL = ConfigSSL {jsSSLBind :: ByteString, jsSSLCert :: FilePath, jsSSLChainCert :: Bool, jsSSLKey :: FilePath, jsSSLPort :: Int}
    -- (a file with a certificate can always have a chain of them here)
    """  #46 (line in Coconut source)


    #: defaultPort :: Int
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('jsSSLBind', 'jsSSLCert', 'jsSSLChainCert', 'jsSSLKey', 'jsSSLPort')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        jsSSLBind: str  #36 (line in Coconut source)
        jsSSLCert: str  #36 (line in Coconut source)
        jsSSLChainCert: bool  #36 (line in Coconut source)
        jsSSLKey: str  #36 (line in Coconut source)
        jsSSLPort: int  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (jsSSLBind, jsSSLCert, jsSSLChainCert, jsSSLKey, jsSSLPort,) = _coconut.data_field_getters(5)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('jsSSLBind', 'jsSSLCert', 'jsSSLChainCert', 'jsSSLKey', 'jsSSLPort'))  #36 (line in Coconut source)

defaultPort = 8023  #50 (line in Coconut source)

#: defaultAddr :: ByteString
defaultAddr = "127.0.0.1"  #53 (line in Coconut source)


class Config(_coconut.NamedTuple("Config", [("jsPort", 'Maybe[int]'), ("jsAddr", 'Maybe[str]'), ("jsCustomHTML", 'Maybe[str]'), ("jsStatic", 'Maybe[str]'), ("jsLog", '_coconut.typing.Callable[[str], IO[T.Any]]'), ("jsWindowReloadOnDisconnect", 'bool'), ("jsCallBufferMode", 'CallBufferMode'), ("jsUseSSL", 'Maybe[ConfigSSL]'), ("jsCheckOrigin", 'bool')])):  #56 (line in Coconut source)
    """
    data Config = Config {jsPort :: Maybe Int, jsAddr :: Maybe ByteString, jsCustomHTML :: Maybe FilePath, jsStatic :: Maybe FilePath, jsLog :: ByteString -> IO (), jsWindowReloadOnDisconnect :: Bool, jsCallBufferMode :: CallBufferMode, jsUseSSL :: Maybe ConfigSSL}
    -- how to serve a user interface:
    --  * jsPort, jsAddr: where. If they're Nothing, that's the PORT and ADDR
    --    environment variables, or 8023 and 127.0.0.1
    --  * jsStatic: a folder to serve at /static
    --  * jsCustomHTML: a file in that folder to have as the page
    --  * jsLog: what to do with messages
    --  * jsWindowReloadOnDisconnect: whether browsers load the page again if
    --    the connection is lost
    --  * jsCheckOrigin, which only the prelude has: whether to refuse a page
    --    of some other website that tries to use this one
    """  #79 (line in Coconut source)


    #: defaultConfig :: Config
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('jsPort', 'jsAddr', 'jsCustomHTML', 'jsStatic', 'jsLog', 'jsWindowReloadOnDisconnect', 'jsCallBufferMode', 'jsUseSSL', 'jsCheckOrigin')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        jsPort: Maybe[int]  #56 (line in Coconut source)
        jsAddr: Maybe[str]  #56 (line in Coconut source)
        jsCustomHTML: Maybe[str]  #56 (line in Coconut source)
        jsStatic: Maybe[str]  #56 (line in Coconut source)
        jsLog: _coconut.typing.Callable[[str], IO[T.Any]]  #56 (line in Coconut source)
        jsWindowReloadOnDisconnect: bool  #56 (line in Coconut source)
        jsCallBufferMode: CallBufferMode  #56 (line in Coconut source)
        jsUseSSL: Maybe[ConfigSSL]  #56 (line in Coconut source)
        jsCheckOrigin: bool  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (jsPort, jsAddr, jsCustomHTML, jsStatic, jsLog, jsWindowReloadOnDisconnect, jsCallBufferMode, jsUseSSL, jsCheckOrigin,) = _coconut.data_field_getters(9)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    def __new__(cls,  #56 (line in Coconut source)
        jsPort: Maybe[int]=nothing,  #57 (line in Coconut source)
        jsAddr: Maybe[str]=nothing,  #58 (line in Coconut source)
        jsCustomHTML: Maybe[str]=nothing,  #59 (line in Coconut source)
        jsStatic: Maybe[str]=nothing,  #60 (line in Coconut source)
        jsLog: _coconut.typing.Callable[[str], IO[T.Any]]=_coconut_partial(hPutStrLn, stderr),  #61 (line in Coconut source)
        jsWindowReloadOnDisconnect: bool=True,  #62 (line in Coconut source)
        jsCallBufferMode: CallBufferMode=FlushOften(),  #63 (line in Coconut source)
        jsUseSSL: Maybe[ConfigSSL]=nothing,  #64 (line in Coconut source)
        jsCheckOrigin: bool=True):  #65 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (jsPort, jsAddr, jsCustomHTML, jsStatic, jsLog, jsWindowReloadOnDisconnect, jsCallBufferMode, jsUseSSL, jsCheckOrigin))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #56 (line in Coconut source)
        _field_defaults = {"jsPort": __new__.__defaults__[0], "jsAddr": __new__.__defaults__[1], "jsCustomHTML": __new__.__defaults__[2], "jsStatic": __new__.__defaults__[3], "jsLog": __new__.__defaults__[4], "jsWindowReloadOnDisconnect": __new__.__defaults__[5], "jsCallBufferMode": __new__.__defaults__[6], "jsUseSSL": __new__.__defaults__[7], "jsCheckOrigin": __new__.__defaults__[8]}  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('jsPort', 'jsAddr', 'jsCustomHTML', 'jsStatic', 'jsLog', 'jsWindowReloadOnDisconnect', 'jsCallBufferMode', 'jsUseSSL', 'jsCheckOrigin'))  #56 (line in Coconut source)

defaultConfig = Config()  #83 (line in Coconut source)


#: type URI = String
if TYPE_CHECKING:  #87 (line in Coconut source)
    URI = _coconut.TypeAliasType("URI", 'str')  # type: _coconut.typing.TypeAlias  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    URI = _coconut_type_alias('URI', 'str', _coconut.globals())  #87 (line in Coconut source)


#: type MimeType = String
if TYPE_CHECKING:  #90 (line in Coconut source)
    MimeType = _coconut.TypeAliasType("MimeType", 'str')  # type: _coconut.typing.TypeAlias  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    MimeType = _coconut_type_alias('MimeType', 'str', _coconut.globals())  #90 (line in Coconut source)



#: type Filepaths = (Integer, Map ByteString (FilePath, MimeType))
if TYPE_CHECKING:  #94 (line in Coconut source)
    Filepaths = _coconut.TypeAliasType("Filepaths", '(_coconut.typing.Tuple[int, T.Mapping[str, (_coconut.typing.Tuple[str, MimeType])]])')  # type: _coconut.typing.TypeAlias  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    Filepaths = _coconut_type_alias('Filepaths', '(_coconut.typing.Tuple[int, T.Mapping[str, (_coconut.typing.Tuple[str, MimeType])]])', _coconut.globals())  #94 (line in Coconut source)



class Server(_coconut.NamedTuple("Server", [("sFiles", 'MVar[Filepaths]'), ("sDirs", 'MVar[Filepaths]'), ("sLog", '_coconut.typing.Callable[[str], IO[T.Any]]')])):  #97 (line in Coconut source)
    """
    data Server = Server {sFiles :: MVar Filepaths, sDirs :: MVar Filepaths, sLog :: ByteString -> IO ()}
    -- the files and folders that it serves
    """  #105 (line in Coconut source)


    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('sFiles', 'sDirs', 'sLog')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        sFiles: MVar[Filepaths]  #97 (line in Coconut source)
        sDirs: MVar[Filepaths]  #97 (line in Coconut source)
        sLog: _coconut.typing.Callable[[str], IO[T.Any]]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sFiles, sDirs, sLog,) = _coconut.data_field_getters(3)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sFiles', 'sDirs', 'sLog'))  #97 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def newServer(log: _coconut.typing.Callable[[str], IO[T.Any]]) -> IO[Server]:  #108 (line in Coconut source)
    """A server that doesn't serve any files yet."""  #109 (line in Coconut source)
    return _coconut_tail_call_of(newMVar(_nothing_served).__bind__)(lambda files: newMVar(_nothing_served).__fmap__(  #110 (line in Coconut source)
        lambda dirs: Server(files, dirs, log)))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newServer)  #108 (line in Coconut source)


_nothing_served: Filepaths = (0, frozendict())  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)


# Messages:


class Comm(_coconut.NamedTuple("Comm", [("commIn", 'TQueue[T.Any]'), ("commOut", 'TQueue[T.Any]'), ("commOpen", 'TVar[bool]'), ("commClose", 'IO[Unit]')])):  #121 (line in Coconut source)
    """
    data Comm = Comm {commIn :: TQueue Value, commOut :: TQueue Value, commOpen :: TVar Bool, commClose :: IO ()}
    -- a connection, over which both sides send JSON
    """  #130 (line in Coconut source)


    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('commIn', 'commOut', 'commOpen', 'commClose')  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        commIn: TQueue[T.Any]  #121 (line in Coconut source)
        commOut: TQueue[T.Any]  #121 (line in Coconut source)
        commOpen: TVar[bool]  #121 (line in Coconut source)
        commClose: IO[Unit]  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (commIn, commOut, commOpen, commClose,) = _coconut.data_field_getters(4)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('commIn', 'commOut', 'commOpen', 'commClose'))  #121 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def writeComm(comm: Comm, value: T.Any) -> STM[Unit]:  #133 (line in Coconut source)
    """
    writeComm :: Comm -> Value -> STM ()
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(writeTQueue)(comm.commOut, value)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeComm)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def readComm(comm: Comm) -> STM[T.Any]:  #140 (line in Coconut source)
    """
    readComm :: Comm -> STM Value
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(readTQueue)(comm.commIn)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readComm)  #140 (line in Coconut source)


class _coconut_union_ClientMsg(_coconut.union_base):  #147 (line in Coconut source)
    """
    data ClientMsg
    -- what a browser says
    """  #151 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    if TYPE_CHECKING:  #147 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Event], _coconut.typing.Type[Result], _coconut.typing.Type[Exception_], _coconut.typing.Type[Quit]], ...]]'  #147 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClientMsg]]'  #147 (line in Coconut source)
    else:  #147 (line in Coconut source)
        _coconut_union_variants = ('Event', 'Result', 'Exception_', 'Quit')  #147 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ClientMsg = _coconut.class_named(_coconut_py_str('ClientMsg'))(_coconut_union_ClientMsg)  #147 (line in Coconut source)
class Event(_coconut_union_ClientMsg, _coconut.NamedTuple("Event", [("name", 'Coupon'), ("arguments", 'T.Any')]), _coconut.union_variant):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('name', 'arguments')  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        name: Coupon  #152 (line in Coconut source)
        arguments: T.Any  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, arguments,) = _coconut.data_field_getters(2)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'arguments'))  #152 (line in Coconut source)
class Result(_coconut_union_ClientMsg, _coconut.NamedTuple("Result", [("contents", 'T.Any')]), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('contents',)  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        contents: T.Any  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contents,) = _coconut.data_field_getters(1)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contents',))  #153 (line in Coconut source)
class Exception_(_coconut_union_ClientMsg, _coconut.NamedTuple("Exception_", [("error", 'str')]), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('error',)  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        error: str  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #154 (line in Coconut source)
class Quit(_coconut_union_ClientMsg, _coconut.collections.namedtuple("Quit", ()), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ()  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)



if TYPE_CHECKING:  #147 (line in Coconut source)
    ClientMsg: _coconut.typing.TypeAlias = Event | Result | Exception_ | Quit  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    _coconut_union_ClientMsg.__union_variants__ = (Event, Result, Exception_, Quit)  #147 (line in Coconut source)
    _coconut_union_ClientMsg.__union__ = _coconut_union_ClientMsg  #147 (line in Coconut source)
    ClientMsg = _coconut_union_ClientMsg  #147 (line in Coconut source)

if TYPE_CHECKING:  #158 (line in Coconut source)
    def clientMsg(value: T.Any) -> ClientMsg:  #158 (line in Coconut source)
        """What some JSON from a browser says."""  #158 (line in Coconut source)

        _coconut_case_item_0 = value  #161 (line in Coconut source)
        if _coconut.bool():  #161 (line in Coconut source)
            name = arguments = _coconut_sentinel  #161 (line in Coconut source)
            return Event(  #161 (line in Coconut source)
                str(name), arguments)  #162 (line in Coconut source)
        _coconut_case_item_1 = value  #164 (line in Coconut source)
        if _coconut.bool():  #164 (line in Coconut source)
            _coconut_case_contents_0 = _coconut_sentinel  #164 (line in Coconut source)
            return Result(_coconut_case_contents_0)  #164 (line in Coconut source)
        _coconut_case_item_2 = value  #165 (line in Coconut source)
        if _coconut.bool():  #165 (line in Coconut source)
            _coconut_case_contents_1 = _coconut_sentinel  #165 (line in Coconut source)
            return Exception_(str(_coconut_case_contents_1))  #165 (line in Coconut source)
        _coconut_case_item_3 = value  #166 (line in Coconut source)
        if _coconut.bool():  #166 (line in Coconut source)
            return Quit()  #166 (line in Coconut source)
        raise ValueError(f"Foreign.JavaScript: Error parsing client message {value!r}")  #168 (line in Coconut source)


else:  #158 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": 'T.Any', "return": 'ClientMsg'})  #158 (line in Coconut source)
    def clientMsg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)
        """What some JSON from a browser says."""  #158 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        if not _coconut_match_check_0:  #161 (line in Coconut source)
            if not TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_case_fact_0 = ((_coconut.isinstance(_coconut_match_args[0], _coconut.dict) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Mapping))) if _coconut_match_args_len == 1 else False  #161 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #161 (line in Coconut source)
                if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #161 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_0, _coconut.dict) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Mapping)):  #161 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0.get("tag", _coconut.missing_item)  #161 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0.get("name", _coconut.missing_item)  #161 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_0.get("arguments", _coconut.missing_item)  #161 (line in Coconut source)
                        if (_coconut_match_temp_1 is not _coconut.missing_item) and (_coconut_match_temp_1 == "Event") and (_coconut_match_temp_2 is not _coconut.missing_item) and (_coconut_match_temp_3 is not _coconut.missing_item):  #161 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_2  #161 (line in Coconut source)
                            _coconut_match_set_name_arguments = _coconut_match_temp_3  #161 (line in Coconut source)
                            if not _coconut_match_kwargs:  #161 (line in Coconut source)
                                _coconut_match_check_0 = True  #161 (line in Coconut source)
                if _coconut_match_check_0:  #161 (line in Coconut source)
                    name = _coconut_match_set_name_name  #161 (line in Coconut source)
                    arguments = _coconut_match_set_name_arguments  #161 (line in Coconut source)

                    return Event(  #161 (line in Coconut source)
                        str(name), arguments)  #162 (line in Coconut source)

        if not _coconut_match_check_0:  #164 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #164 (line in Coconut source)
                if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #164 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_4, _coconut.dict) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Mapping)):  #164 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4.get("tag", _coconut.missing_item)  #164 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4.get("contents", _coconut.missing_item)  #164 (line in Coconut source)
                        if (_coconut_match_temp_5 is not _coconut.missing_item) and (_coconut_match_temp_5 == "Result") and (_coconut_match_temp_6 is not _coconut.missing_item):  #164 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_6  #164 (line in Coconut source)
                            if not _coconut_match_kwargs:  #164 (line in Coconut source)
                                _coconut_match_check_0 = True  #164 (line in Coconut source)
                if _coconut_match_check_0:  #164 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #164 (line in Coconut source)

                    return Result(contents)  #164 (line in Coconut source)

        if not _coconut_match_check_0:  #165 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #165 (line in Coconut source)
                if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #165 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_7, _coconut.dict) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Mapping)):  #165 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7.get("tag", _coconut.missing_item)  #165 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7.get("contents", _coconut.missing_item)  #165 (line in Coconut source)
                        if (_coconut_match_temp_8 is not _coconut.missing_item) and (_coconut_match_temp_8 == "Exception") and (_coconut_match_temp_9 is not _coconut.missing_item):  #165 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_9  #165 (line in Coconut source)
                            if not _coconut_match_kwargs:  #165 (line in Coconut source)
                                _coconut_match_check_0 = True  #165 (line in Coconut source)
                if _coconut_match_check_0:  #165 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #165 (line in Coconut source)

                    return Exception_(str(contents))  #165 (line in Coconut source)

        if not _coconut_match_check_0:  #166 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #166 (line in Coconut source)
                if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #166 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_10, _coconut.dict) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Mapping)):  #166 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10.get("tag", _coconut.missing_item)  #166 (line in Coconut source)
                        if (_coconut_match_temp_11 is not _coconut.missing_item) and (_coconut_match_temp_11 == "Quit"):  #166 (line in Coconut source)
                            if not _coconut_match_kwargs:  #166 (line in Coconut source)
                                _coconut_match_check_0 = True  #166 (line in Coconut source)
                if _coconut_match_check_0:  #166 (line in Coconut source)

                    return Quit()  #166 (line in Coconut source)

        if not _coconut_match_check_0:  #167 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #167 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_12  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_0 = True  #167 (line in Coconut source)
            if _coconut_match_check_0:  #167 (line in Coconut source)
                value = _coconut_match_set_name_value  #167 (line in Coconut source)

                raise ValueError(f"Foreign.JavaScript: Error parsing client message {value!r}")  #168 (line in Coconut source)



        if _coconut_match_check_0 is False:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def clientMsg', _coconut_match_args, _coconut_match_kwargs)  #158 (line in Coconut source)




class _coconut_union_ServerMsg(_coconut.union_base):  #171 (line in Coconut source)
    """
    data ServerMsg
    -- what the server says: code to run, code whose value to send back, a
    --  message for the browser's log, or to put the time into that
    """  #176 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    if TYPE_CHECKING:  #171 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RunEval], _coconut.typing.Type[CallEval], _coconut.typing.Type[Debug], _coconut.typing.Type[Timestamp]], ...]]'  #171 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ServerMsg]]'  #171 (line in Coconut source)
    else:  #171 (line in Coconut source)
        _coconut_union_variants = ('RunEval', 'CallEval', 'Debug', 'Timestamp')  #171 (line in Coconut source)

    if TYPE_CHECKING:  #183 (line in Coconut source)
        def __toJSON__(self: ServerMsg) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #183 (line in Coconut source)

            if _coconut.isinstance(self, Timestamp):  #185 (line in Coconut source)
                return {"tag": "Timestamp"}  #185 (line in Coconut source)
            msg = self  #186 (line in Coconut source)
            return {"tag": type(msg).__name__, "contents": T.cast(T.Any, msg)[0]}  #186 (line in Coconut source)


    else:  #183 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'T.Any'}, classdict=_coconut.locals())  #183 (line in Coconut source)
        def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #183 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #183 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #183 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
            if not _coconut_match_check_1:  #185 (line in Coconut source)
                if _coconut_match_args_len == 1:  #185 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #185 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Timestamp):  #185 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Timestamp and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, Timestamp, 'Timestamp', 0)  #185 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #185 (line in Coconut source)
                            if not _coconut_match_kwargs:  #185 (line in Coconut source)
                                _coconut_match_check_1 = True  #185 (line in Coconut source)
                if _coconut_match_check_1:  #185 (line in Coconut source)

                    return {"tag": "Timestamp"}  #185 (line in Coconut source)

            if not _coconut_match_check_1:  #186 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #186 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_15  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_1 = True  #186 (line in Coconut source)
                if _coconut_match_check_1:  #186 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #186 (line in Coconut source)

                    return {"tag": type(msg).__name__, "contents": T.cast(T.Any, msg)[0]}  #186 (line in Coconut source)



            if _coconut_match_check_1 is False:  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #171 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ServerMsg = _coconut.class_named(_coconut_py_str('ServerMsg'))(_coconut_union_ServerMsg)  #171 (line in Coconut source)
class RunEval(_coconut_union_ServerMsg, _coconut.NamedTuple("RunEval", [("code", 'str')]), _coconut.union_variant):  #177 (line in Coconut source)
    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ('code',)  #177 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #177 (line in Coconut source)
    def __eq__(self, other):  #177 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #177 (line in Coconut source)
    def __hash__(self):  #177 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        code: str  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #177 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #177 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #177 (line in Coconut source)
class CallEval(_coconut_union_ServerMsg, _coconut.NamedTuple("CallEval", [("code", 'str')]), _coconut.union_variant):  #178 (line in Coconut source)
    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('code',)  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        code: str  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #178 (line in Coconut source)
class Debug(_coconut_union_ServerMsg, _coconut.NamedTuple("Debug", [("message", 'str')]), _coconut.union_variant):  #179 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('message',)  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        message: str  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #179 (line in Coconut source)
class Timestamp(_coconut_union_ServerMsg, _coconut.collections.namedtuple("Timestamp", ()), _coconut.union_variant):  #180 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ()  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    ServerMsg: _coconut.typing.TypeAlias = RunEval | CallEval | Debug | Timestamp  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    _coconut_union_ServerMsg.__union_variants__ = (RunEval, CallEval, Debug, Timestamp)  #171 (line in Coconut source)
    _coconut_union_ServerMsg.__union__ = _coconut_union_ServerMsg  #171 (line in Coconut source)
    ServerMsg = _coconut_union_ServerMsg  #171 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def writeServer(comm: Comm, msg: ServerMsg) -> STM[Unit]:  #189 (line in Coconut source)
    """
    writeServer :: Comm -> ServerMsg -> STM ()
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(writeComm)(comm, msg.__toJSON__())  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeServer)  #189 (line in Coconut source)


class JavaScriptException(Exception):  #196 (line in Coconut source)
    """
    data JavaScriptException = JavaScriptException String
    -- what goes wrong in the browser
    """  #200 (line in Coconut source)

    def __str__(self) -> str:  #202 (line in Coconut source)
        return "JavaScript error: " + super().__str__()  #202 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #202 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #202 (line in Coconut source)

class WindowClosed(ConnectionError):  #205 (line in Coconut source)
    """What's thrown by trying to do something in a window that's closed already."""  #206 (line in Coconut source)


# Windows:


class JSPtr(_coconut.NamedTuple("JSPtr", [("unsJSPtr", 'Coupon')])):  #212 (line in Coconut source)
    """
    newtype JSPtr = JSPtr {unsJSPtr :: Coupon}
    """  #215 (line in Coconut source)


    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ('unsJSPtr',)  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        unsJSPtr: Coupon  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unsJSPtr,) = _coconut.data_field_getters(1)  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unsJSPtr',))  #212 (line in Coconut source)

class JSObject(RemotePtr[JSPtr]):  #218 (line in Coconut source)
    """
    type JSObject = RemotePtr JSPtr
    -- an object in the browser, which can be an argument in an ffi call, and
    --  is let go of there once nothing here uses it any more
    """  #223 (line in Coconut source)

    def __repr__(self) -> str:  #225 (line in Coconut source)
        return f"<JSObject {self.coupon}>"  #225 (line in Coconut source)


    #: type HsEvent = RemotePtr (Value -> IO ())
    #: -- a function here that the browser can call

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #225 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #225 (line in Coconut source)

if TYPE_CHECKING:  #230 (line in Coconut source)
    HsEvent = _coconut.TypeAliasType("HsEvent", 'RemotePtr[_coconut.typing.Callable[[T.Any], IO[T.Any]]]')  # type: _coconut.typing.TypeAlias  #230 (line in Coconut source)
else:  #230 (line in Coconut source)
    HsEvent = _coconut_type_alias('HsEvent', 'RemotePtr[_coconut.typing.Callable[[T.Any], IO[T.Any]]]', _coconut.globals())  #230 (line in Coconut source)



#: type RequestInfo = [Cookie]
if TYPE_CHECKING:  #234 (line in Coconut source)
    RequestInfo = _coconut.TypeAliasType("RequestInfo", 'Cookies')  # type: _coconut.typing.TypeAlias  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    RequestInfo = _coconut_type_alias('RequestInfo', 'Cookies', _coconut.globals())  #234 (line in Coconut source)



class Window(_coconut.NamedTuple("Window", [("getServer", 'Server'), ("getCookies", 'RequestInfo'), ("runEval", '_coconut.typing.Callable[[str], IO[T.Any]]'), ("callEval", '_coconut.typing.Callable[[str], IO[T.Any]]'), ("timestamp", 'IO[T.Any]'), ("debug", '_coconut.typing.Callable[[str], IO[T.Any]]'), ("onDisconnect", '_coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]'), ("wCallBuffer", 'TQueue[str]'), ("wCallBufferMode", 'TVar[CallBufferMode]'), ("wFlushing", 'MVar[Unit]'), ("wUnused", 'T.Any'), ("root", 'RemotePtr[Unit]'), ("wEventHandlers", 'Vendor[_coconut.typing.Callable[[T.Any], IO[T.Any]]]'), ("wJSObjects", 'Vendor[JSPtr]')])):  #237 (line in Coconut source)
    """
    data Window
    -- a browser's window that's connected to this program: root is a pointer
    --  that lasts as long as it does, and getCookies are the cookies that its
    --  request had
    """  #258 (line in Coconut source)
    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ('getServer', 'getCookies', 'runEval', 'callEval', 'timestamp', 'debug', 'onDisconnect', 'wCallBuffer', 'wCallBufferMode', 'wFlushing', 'wUnused', 'root', 'wEventHandlers', 'wJSObjects')  #237 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        getServer: Server  #237 (line in Coconut source)
        getCookies: RequestInfo  #237 (line in Coconut source)
        runEval: _coconut.typing.Callable[[str], IO[T.Any]]  #237 (line in Coconut source)
        callEval: _coconut.typing.Callable[[str], IO[T.Any]]  #237 (line in Coconut source)
        timestamp: IO[T.Any]  #237 (line in Coconut source)
        debug: _coconut.typing.Callable[[str], IO[T.Any]]  #237 (line in Coconut source)
        onDisconnect: _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]  #237 (line in Coconut source)
        wCallBuffer: TQueue[str]  #237 (line in Coconut source)
        wCallBufferMode: TVar[CallBufferMode]  #237 (line in Coconut source)
        wFlushing: MVar[Unit]  #237 (line in Coconut source)
        wUnused: T.Any  #237 (line in Coconut source)
        root: RemotePtr[Unit]  #237 (line in Coconut source)
        wEventHandlers: Vendor[_coconut.typing.Callable[[T.Any], IO[T.Any]]]  #237 (line in Coconut source)
        wJSObjects: Vendor[JSPtr]  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getServer, getCookies, runEval, callEval, timestamp, debug, onDisconnect, wCallBuffer, wCallBufferMode, wFlushing, wUnused, root, wEventHandlers, wJSObjects,) = _coconut.data_field_getters(14)  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)

    def __repr__(self) -> str:  #259 (line in Coconut source)
        return "<Window>"  #259 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getServer', 'getCookies', 'runEval', 'callEval', 'timestamp', 'debug', 'onDisconnect', 'wCallBuffer', 'wCallBufferMode', 'wFlushing', 'wUnused', 'root', 'wEventHandlers', 'wJSObjects'))  #259 (line in Coconut source)

def _new_partial_window() -> Window:  #262 (line in Coconut source)
    nop = const(IO.__pure__(()))  #263 (line in Coconut source)
    return Window(  #264 (line in Coconut source)
        unIO(newServer(nop)), [],  #265 (line in Coconut source)
        nop,  #267 (line in Coconut source)
        nop,  #268 (line in Coconut source)
        IO.__pure__(()),  #269 (line in Coconut source)
        nop,  #270 (line in Coconut source)
        nop,  #271 (line in Coconut source)
        unIO(newTQueueIO),  #272 (line in Coconut source)
        unIO(newTVarIO(NoBuffering())),  #273 (line in Coconut source)
        unIO(newMVar(())),  #274 (line in Coconut source)
        # The coupons of objects that nothing uses any more. (Whatever is going on when that's
        # noticed could be holding a lock, so nothing but this is done with them then.)
        _deque(),  #277 (line in Coconut source)
        RemotePtr("", (), unIO(newVendor)),  #278 (line in Coconut source)
        unIO(newVendor),  #279 (line in Coconut source)
        unIO(newVendor))  #280 (line in Coconut source)


#: newPartialWindow :: IO Window
#: -- one that isn't connected to anything, whose functions do nothing
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_partial_window)  #262 (line in Coconut source)


newPartialWindow: IO[Window] = IO(_new_partial_window)  #286 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #286 (line in Coconut source)


__all__ = [  #289 (line in Coconut source)
    "CallBufferMode",  #290 (line in Coconut source)
    "NoBuffering",  #291 (line in Coconut source)
    "BufferRun",  #292 (line in Coconut source)
    "FlushOften",  #293 (line in Coconut source)
    "FlushPeriodically",  #294 (line in Coconut source)
    "ConfigSSL",  #295 (line in Coconut source)
    "defaultPort",  #296 (line in Coconut source)
    "defaultAddr",  #297 (line in Coconut source)
    "Config",  #298 (line in Coconut source)
    "defaultConfig",  #299 (line in Coconut source)
    "URI",  #300 (line in Coconut source)
    "MimeType",  #301 (line in Coconut source)
    "Filepaths",  #302 (line in Coconut source)
    "Server",  #303 (line in Coconut source)
    "newServer",  #304 (line in Coconut source)
    "Comm",  #305 (line in Coconut source)
    "writeComm",  #306 (line in Coconut source)
    "readComm",  #307 (line in Coconut source)
    "ClientMsg",  #308 (line in Coconut source)
    "clientMsg",  #309 (line in Coconut source)
    "Event",  #310 (line in Coconut source)
    "Result",  #311 (line in Coconut source)
    "Exception_",  #312 (line in Coconut source)
    "Quit",  #313 (line in Coconut source)
    "ServerMsg",  #314 (line in Coconut source)
    "RunEval",  #315 (line in Coconut source)
    "CallEval",  #316 (line in Coconut source)
    "Debug",  #317 (line in Coconut source)
    "Timestamp",  #318 (line in Coconut source)
    "writeServer",  #319 (line in Coconut source)
    "JavaScriptException",  #320 (line in Coconut source)
    "WindowClosed",  #321 (line in Coconut source)
    "JSPtr",  #322 (line in Coconut source)
    "JSObject",  #323 (line in Coconut source)
    "HsEvent",  #324 (line in Coconut source)
    "RequestInfo",  #325 (line in Coconut source)
    "Window",  #326 (line in Coconut source)
    "newPartialWindow"]  #327 (line in Coconut source)
