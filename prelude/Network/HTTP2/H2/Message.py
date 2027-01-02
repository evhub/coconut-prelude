#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe326731a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/HTTP2/H2/Message.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.H2.Message: sends requests and responses on their streams.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import seqM  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import finally_  #12 (line in Coconut source)
from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #13 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #13 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #13 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #13 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #13 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #14 (line in Coconut source)
from prelude.Data.IORef import IORef  #15 (line in Coconut source)
from prelude.Data.IORef import newIORef  #15 (line in Coconut source)
from prelude.Data.IORef import readIORef  #15 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #15 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderList  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import AnyNextTrailersMaker  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Closer  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import FileSpec  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import NextTrailersMaker  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBody  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyBuilder  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyFile  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyIface  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyNone  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyStreaming  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyStreamingIface  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutObj  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import PositionRead  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Refresher  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Sentinel  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamCancelled  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamOutOfScope  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamPushedFinal  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamTerminated  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Trailers  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import TrailersMaker  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import defaultTrailersMaker  #17 (line in Coconut source)
from prelude.Network.HTTP2.Frame import Cancel  #41 (line in Coconut source)
from prelude.Network.HTTP2.Frame import InternalError  #41 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Body  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Context  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Fields  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Outgoing  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Stream  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import closeStream  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import endBody  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import orGiveUp  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import sendChunk  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import sendFields  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import untilSent  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Headers import tokenHeaders  #55 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import Config  #56 (line in Coconut source)


class _coconut_union_Content(_coconut.union_base):  #59 (line in Coconut source)
    """A body, as far as it can be got ready before its header is sent."""  #60 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Whole], _coconut.typing.Type[Empty], _coconut.typing.Type[Pieces]], ...]]'  #59 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        _coconut_union_variants = ('Whole', 'Empty', 'Pieces')  #59 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Content = _coconut.class_named(_coconut_py_str('Content'))(_coconut_union_Content)  #59 (line in Coconut source)
class Whole(_coconut_union_Content, _coconut.NamedTuple("Whole", [("chunks", '_coconut.typing.Sequence[bytes]'), ("trailers", 'TokenHeaderList')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('chunks', 'trailers')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        chunks: _coconut.typing.Sequence[bytes]  #61 (line in Coconut source)
        trailers: TokenHeaderList  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunks, trailers,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunks', 'trailers'))  #61 (line in Coconut source)
class Empty(_coconut_union_Content, _coconut.collections.namedtuple("Empty", ()), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

class Pieces(_coconut_union_Content, _coconut.NamedTuple("Pieces", [("send", '_coconut.typing.Callable[[Context, Stream], IO[T.Any]]')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('send',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        send: _coconut.typing.Callable[[Context, Stream], IO[T.Any]]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (send,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('send',))  #63 (line in Coconut source)


# Trailers:


if TYPE_CHECKING:  #59 (line in Coconut source)
    Content: _coconut.typing.TypeAlias = Whole | Empty | Pieces  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (Whole, Empty, Pieces)  #59 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #59 (line in Coconut source)
    Content = _coconut_union_Content  #59 (line in Coconut source)

if TYPE_CHECKING:  #69 (line in Coconut source)
    def _next_maker(maker: AnyNextTrailersMaker) -> TrailersMaker:  #69 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #69 (line in Coconut source)
            if _coconut.isinstance(maker, _coconut.unhandled_data_type(NextTrailersMaker, 1)[0] or NextTrailersMaker) or _coconut.isinstance(maker, _coconut.unhandled_data_type(Trailers, 1)[0] or Trailers):  #69 (line in Coconut source)
                pass  #69 (line in Coconut source)
            else:  #69 (line in Coconut source)
                _coconut.match_must_be_total(maker)  #69 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, NextTrailersMaker, 'NextTrailersMaker', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Trailers, 'Trailers', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        if _coconut.isinstance(maker, NextTrailersMaker):  #71 (line in Coconut source)
            _coconut_case_maker_0 = _coconut.data_fields_tuple(_coconut.fields_of(NextTrailersMaker)(maker))[0]  #71 (line in Coconut source)
            return _coconut_case_maker_0  #71 (line in Coconut source)
        if _coconut.isinstance(maker, Trailers):  #72 (line in Coconut source)
            return defaultTrailersMaker  #72 (line in Coconut source)


        raise _coconut.NotImplementedError  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_match_params('1 maker', {"maker": 'AnyNextTrailersMaker', "return": 'TrailersMaker'})  #69 (line in Coconut source)
    def _next_maker(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NextTrailersMaker if TYPE_CHECKING or _coconut_type(NextTrailersMaker) is _coconut_type else _coconut_checkable(NextTrailersMaker)):  #71 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, NextTrailersMaker, 'NextTrailersMaker', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_maker = _coconut_match_temp_1[0]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_0 = True  #71 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #71 (line in Coconut source)
                        _coconut_match_check_0 = None  #71 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, NextTrailersMaker, 'NextTrailersMaker', 1, ())  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                maker = _coconut_match_set_name_maker  #71 (line in Coconut source)

                return maker  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Trailers if TYPE_CHECKING or _coconut_type(Trailers) is _coconut_type else _coconut_checkable(Trailers)):  #72 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Trailers, 'Trailers', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #72 (line in Coconut source)
                        _coconut_match_check_0 = None  #72 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Trailers, 'Trailers', 1, ())  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)

                return defaultTrailersMaker  #72 (line in Coconut source)



        if not _coconut_match_check_0:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_maker', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #69 (line in Coconut source)




if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _fields_of(maker: AnyNextTrailersMaker) -> TokenHeaderList:  #75 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #75 (line in Coconut source)
            if _coconut.isinstance(maker, _coconut.unhandled_data_type(Trailers, 1)[0] or Trailers) or _coconut.isinstance(maker, _coconut.unhandled_data_type(NextTrailersMaker, 1)[0] or NextTrailersMaker):  #75 (line in Coconut source)
                pass  #75 (line in Coconut source)
            else:  #75 (line in Coconut source)
                _coconut.match_must_be_total(maker)  #75 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Trailers, 'Trailers', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, NextTrailersMaker, 'NextTrailersMaker', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        if _coconut.isinstance(maker, Trailers):  #77 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(Trailers)(maker))[0]  #77 (line in Coconut source)
            return tokenHeaders(fields)  #77 (line in Coconut source)
        if _coconut.isinstance(maker, NextTrailersMaker):  #78 (line in Coconut source)
            return []  #78 (line in Coconut source)


        raise _coconut.NotImplementedError  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('1 maker', {"maker": 'AnyNextTrailersMaker', "return": 'TokenHeaderList'})  #75 (line in Coconut source)
    def _fields_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        if not _coconut_match_check_1:  #77 (line in Coconut source)
            if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Trailers if TYPE_CHECKING or _coconut_type(Trailers) is _coconut_type else _coconut_checkable(Trailers)):  #77 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Trailers, 'Trailers', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_5[0]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_1 = True  #77 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #77 (line in Coconut source)
                        _coconut_match_check_1 = None  #77 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Trailers, 'Trailers', 1, ())  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #77 (line in Coconut source)

                return _coconut_tail_call_of(tokenHeaders)(fields)  #77 (line in Coconut source)

        if not _coconut_match_check_1:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, NextTrailersMaker if TYPE_CHECKING or _coconut_type(NextTrailersMaker) is _coconut_type else _coconut_checkable(NextTrailersMaker)):  #78 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, NextTrailersMaker, 'NextTrailersMaker', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_1 = True  #78 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #78 (line in Coconut source)
                        _coconut_match_check_1 = None  #78 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, NextTrailersMaker, 'NextTrailersMaker', 1, ())  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)

                return []  #78 (line in Coconut source)



        if not _coconut_match_check_1:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fields_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #75 (line in Coconut source)




@do  #81 (line in Coconut source)
@_coconut_lazy_annotated  #82 (line in Coconut source)
async def _noted(maker: IORef[TrailersMaker], chunk: bytes) -> IO[Unit]:  #82 (line in Coconut source)
    """Tells what makes the trailers about a piece of the body."""  #83 (line in Coconut source)
    current = await readIORef(maker)  #84 (line in Coconut source)
    if current is defaultTrailersMaker or not chunk:  #85 (line in Coconut source)
        return IO.__pure__(())  #86 (line in Coconut source)
    return current(Just(chunk)).__bind__(lambda new: writeIORef(maker, _next_maker(new)))  #87 (line in Coconut source)



@_coconut_tco  #90 (line in Coconut source)
def _trailers(maker: IORef[TrailersMaker]) -> IO[TokenHeaderList]:  #90 (line in Coconut source)
    return _coconut_tail_call_of(readIORef(maker).__bind__(lambda current: current(nothing)).__fmap__)(_fields_of)  #91 (line in Coconut source)


# Bodies:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trailers)  #90 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def prepared(config: Config, body: OutBody, maker: TrailersMaker) -> IO[Content]:  #97 (line in Coconut source)
        """Gets a body ready, which can go wrong before anything is sent."""  #97 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #97 (line in Coconut source)
            if _coconut.isinstance(body, _coconut.unhandled_data_type(OutBodyNone, 0)[0] or OutBodyNone) or _coconut.isinstance(body, _coconut.unhandled_data_type(OutBodyBuilder, 1)[0] or OutBodyBuilder) or _coconut.isinstance(body, _coconut.unhandled_data_type(OutBodyStreaming, 1)[0] or OutBodyStreaming) or _coconut.isinstance(body, _coconut.unhandled_data_type(OutBodyStreamingIface, 1)[0] or OutBodyStreamingIface):  #97 (line in Coconut source)
                pass  #97 (line in Coconut source)
            elif _coconut.isinstance(body, _coconut.unhandled_data_type(OutBodyFile, 1)[0] or OutBodyFile):  #97 (line in Coconut source)
                _coconut.match_unhandled(body)  #97 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(OutBodyFile)(body))[0]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(FileSpec, 3)[0] or FileSpec):  #97 (line in Coconut source)
                    pass  #97 (line in Coconut source)
                else:  #97 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                _coconut.match_must_be_total(body)  #97 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, OutBodyNone, 'OutBodyNone', 0)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, OutBodyBuilder, 'OutBodyBuilder', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, OutBodyFile, 'OutBodyFile', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, FileSpec, 'FileSpec', 3)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, OutBodyStreaming, 'OutBodyStreaming', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, OutBodyStreamingIface, 'OutBodyStreamingIface', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(OutBodyNone, _coconut.typing.cast(OutBodyNone, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #101 (line in Coconut source)
        if _coconut.is_instance(body, _coconut_case_instance_0):  #101 (line in Coconut source)
            return IO.__pure__(Empty())  #101 (line in Coconut source)

        if _coconut.isinstance(body, OutBodyBuilder):  #103 (line in Coconut source)
            builder = _coconut.data_fields_tuple(_coconut.fields_of(OutBodyBuilder)(body))[0]  #103 (line in Coconut source)
            return (newIORef(maker).__bind__(lambda ref: _whole(builder, ref)))  #104 (line in Coconut source)

        if _coconut.isinstance(body, OutBodyFile) and _coconut.bool():  #107 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(OutBodyFile)(body))[0]  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, FileSpec)  #107 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(FileSpec)(_coconut_case_item_0))[0]  #107 (line in Coconut source)
            offset = _coconut.data_fields_tuple(_coconut.fields_of(FileSpec)(_coconut_case_item_0))[1]  #107 (line in Coconut source)
            size = _coconut.data_fields_tuple(_coconut.fields_of(FileSpec)(_coconut_case_item_0))[2]  #107 (line in Coconut source)
            @do  #108 (line in Coconut source)
            @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Content": lambda: not TYPE_CHECKING and Content})  #109 (line in Coconut source)
            async def opened() -> IO[Content]:  #109 (line in Coconut source)
                readAt, sentinel = await config.confPositionReadMaker(path)  #110 (line in Coconut source)
                ref = await newIORef(maker)  #111 (line in Coconut source)
                return IO.__pure__(Pieces(lambda ctx, stream:  #112 (line in Coconut source)
                    ((finally_)(  #114 (line in Coconut source)
                    _file(ctx, stream, ref, readAt, sentinel, offset, offset + size),  #113 (line in Coconut source)
                    _closed(sentinel)))))  #114 (line in Coconut source)


            return opened()  #117 (line in Coconut source)

        if _coconut.isinstance(body, OutBodyStreaming):  #119 (line in Coconut source)
            _coconut_case_body_0 = _coconut_sentinel  #119 (line in Coconut source)
            return prepared(  #119 (line in Coconut source)
                config,  #120 (line in Coconut source)
                OutBodyStreamingIface(lambda iface: _coconut_case_body_0(iface.outBodyPush, iface.outBodyFlush)),  #121 (line in Coconut source)
                maker)  #122 (line in Coconut source)

        if _coconut.isinstance(body, OutBodyStreamingIface):  #125 (line in Coconut source)
            _coconut_case_body_1 = _coconut_sentinel  #125 (line in Coconut source)
            return (newIORef(maker).__fmap__(  #126 (line in Coconut source)
                    lambda ref: Pieces(lambda ctx, stream: _streaming(ctx, stream, ref, _coconut_case_body_1))))  #127 (line in Coconut source)


        raise _coconut.NotImplementedError  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('2 config, body, maker', {"config": 'Config', "body": 'OutBody', "maker": 'TrailersMaker', "return": 'IO[Content]'})  #97 (line in Coconut source)
    def prepared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """Gets a body ready, which can go wrong before anything is sent."""  #97 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
        if not _coconut_match_check_2:  #101 (line in Coconut source)
            if _coconut_match_args_len == 3:  #101 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, OutBodyNone if TYPE_CHECKING or _coconut_type(OutBodyNone) is _coconut_type else _coconut_checkable(OutBodyNone)):  #101 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, OutBodyNone, 'OutBodyNone', 0)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_2 = True  #101 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #101 (line in Coconut source)
                        _coconut_match_check_2 = None  #101 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_8, OutBodyNone, 'OutBodyNone', 0, ())  #101 (line in Coconut source)
            if _coconut_match_check_2:  #101 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(Empty())  #101 (line in Coconut source)


        if not _coconut_match_check_2:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("maker" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #103 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("maker")  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, OutBodyBuilder if TYPE_CHECKING or _coconut_type(OutBodyBuilder) is _coconut_type else _coconut_checkable(OutBodyBuilder)):  #103 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, OutBodyBuilder, 'OutBodyBuilder', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    _coconut_match_set_name_maker = _coconut_match_temp_11  #103 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_12[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_2 = True  #103 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #103 (line in Coconut source)
                        _coconut_match_check_2 = None  #103 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_10, OutBodyBuilder, 'OutBodyBuilder', 1, ())  #103 (line in Coconut source)
            if _coconut_match_check_2:  #103 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #103 (line in Coconut source)
                maker = _coconut_match_set_name_maker  #103 (line in Coconut source)

                return _coconut_tail_call_of(newIORef(maker).__bind__)(lambda ref: _whole(builder, ref))  #104 (line in Coconut source)


        if not _coconut_match_check_2:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("config" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("maker" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #107 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("maker")  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, OutBodyFile if TYPE_CHECKING or _coconut_type(OutBodyFile) is _coconut_type else _coconut_checkable(OutBodyFile)):  #107 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, OutBodyFile, 'OutBodyFile', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    _coconut_match_set_name_maker = _coconut_match_temp_14  #107 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #107 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[0]  #107 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, FileSpec if TYPE_CHECKING or _coconut_type(FileSpec) is _coconut_type else _coconut_checkable(FileSpec)):  #107 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, FileSpec, 'FileSpec', 3)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #107 (line in Coconut source)
                                _coconut_match_set_name_path = _coconut_match_temp_17[0]  #107 (line in Coconut source)
                                _coconut_match_set_name_offset = _coconut_match_temp_17[1]  #107 (line in Coconut source)
                                _coconut_match_set_name_size = _coconut_match_temp_17[2]  #107 (line in Coconut source)
                                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                    _coconut_match_check_2 = True  #107 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #107 (line in Coconut source)
                                _coconut_match_check_2 = None  #107 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_16, FileSpec, 'FileSpec', 3, ())  #107 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #107 (line in Coconut source)
                        _coconut_match_check_2 = None  #107 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, OutBodyFile, 'OutBodyFile', 1, ())  #107 (line in Coconut source)
            if _coconut_match_check_2:  #107 (line in Coconut source)
                config = _coconut_match_set_name_config  #107 (line in Coconut source)
                path = _coconut_match_set_name_path  #107 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #107 (line in Coconut source)
                size = _coconut_match_set_name_size  #107 (line in Coconut source)
                maker = _coconut_match_set_name_maker  #107 (line in Coconut source)

                @do  #108 (line in Coconut source)
                @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Content": lambda: not TYPE_CHECKING and Content})  #109 (line in Coconut source)
                async def opened() -> IO[Content]:  #109 (line in Coconut source)
                    readAt, sentinel = await config.confPositionReadMaker(path)  #110 (line in Coconut source)
                    ref = await newIORef(maker)  #111 (line in Coconut source)
                    return IO.__pure__(Pieces(lambda ctx, stream:  #112 (line in Coconut source)
                        ((finally_)(  #114 (line in Coconut source)
                        _file(ctx, stream, ref, readAt, sentinel, offset, offset + size),  #113 (line in Coconut source)
                        _closed(sentinel)))))  #114 (line in Coconut source)


                return _coconut_tail_call_of(opened)()  #117 (line in Coconut source)


        if not _coconut_match_check_2:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("config" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("maker" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #119 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("maker")  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, OutBodyStreaming if TYPE_CHECKING or _coconut_type(OutBodyStreaming) is _coconut_type else _coconut_checkable(OutBodyStreaming)):  #119 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, OutBodyStreaming, 'OutBodyStreaming', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    _coconut_match_set_name_maker = _coconut_match_temp_19  #119 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_20[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_2 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #119 (line in Coconut source)
                        _coconut_match_check_2 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_18, OutBodyStreaming, 'OutBodyStreaming', 1, ())  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                config = _coconut_match_set_name_config  #119 (line in Coconut source)
                body = _coconut_match_set_name_body  #119 (line in Coconut source)
                maker = _coconut_match_set_name_maker  #119 (line in Coconut source)

                return _coconut_tail_call_of(prepared)(  #119 (line in Coconut source)
                    config,  #120 (line in Coconut source)
                    OutBodyStreamingIface(lambda iface: body(iface.outBodyPush, iface.outBodyFlush)),  #121 (line in Coconut source)
                    maker)  #122 (line in Coconut source)


        if not _coconut_match_check_2:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("maker" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #125 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("maker")  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, OutBodyStreamingIface if TYPE_CHECKING or _coconut_type(OutBodyStreamingIface) is _coconut_type else _coconut_checkable(OutBodyStreamingIface)):  #125 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, OutBodyStreamingIface, 'OutBodyStreamingIface', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                    _coconut_match_set_name_maker = _coconut_match_temp_22  #125 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_23[0]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_2 = True  #125 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #125 (line in Coconut source)
                        _coconut_match_check_2 = None  #125 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_21, OutBodyStreamingIface, 'OutBodyStreamingIface', 1, ())  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)
                body = _coconut_match_set_name_body  #125 (line in Coconut source)
                maker = _coconut_match_set_name_maker  #125 (line in Coconut source)

                return _coconut_tail_call_of(newIORef(maker).__fmap__)(  #126 (line in Coconut source)
                        lambda ref: Pieces(lambda ctx, stream: _streaming(ctx, stream, ref, body)))  #127 (line in Coconut source)



        if not _coconut_match_check_2:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def prepared', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #97 (line in Coconut source)




@do  #132 (line in Coconut source)
@_coconut_lazy_annotated  #133 (line in Coconut source)
async def _whole(builder: Builder, maker: IORef[TrailersMaker]) -> IO[Content]:  #133 (line in Coconut source)
    chunks = await IO(lambda: [chunk for chunk in builder.chunks() if chunk])  #134 (line in Coconut source)
    await mapM_(_coconut_partial(_noted, maker), chunks)  #135 (line in Coconut source)
    return _trailers(maker).__fmap__(_coconut_partial(Whole, chunks))  #136 (line in Coconut source)



@do  #139 (line in Coconut source)
@_coconut_lazy_annotated  #140 (line in Coconut source)
async def _push(  #140 (line in Coconut source)
    ctx: Context,  #141 (line in Coconut source)
    stream: Stream,  #142 (line in Coconut source)
    maker: IORef[TrailersMaker],  #143 (line in Coconut source)
    chunk: bytes  #144 (line in Coconut source)
    ) -> IO[Unit]:  #145 (line in Coconut source)
    await _noted(maker, chunk)  #146 (line in Coconut source)
    return (  #147 (line in Coconut source)
        atomically(orGiveUp(stream, sendChunk(ctx, stream, chunk)))  #148 (line in Coconut source)
        if chunk  #149 (line in Coconut source)
        else IO.__pure__(()))  #150 (line in Coconut source)



@do  #154 (line in Coconut source)
@_coconut_lazy_annotated  #155 (line in Coconut source)
async def _end(ctx: Context, stream: Stream, maker: IORef[TrailersMaker]) -> IO[Unit]:  #155 (line in Coconut source)
    trailers = await _trailers(maker)  #156 (line in Coconut source)
    return atomically(endBody(ctx, stream, trailers))  #157 (line in Coconut source)


#: how much of a file is read at a time

_PIECE = 65536  #161 (line in Coconut source)


if TYPE_CHECKING:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def _closed(sentinel: Sentinel) -> IO[Unit]:  #164 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #164 (line in Coconut source)
            if _coconut.isinstance(sentinel, _coconut.unhandled_data_type(Closer, 1)[0] or Closer) or _coconut.isinstance(sentinel, _coconut.unhandled_data_type(Refresher, 1)[0] or Refresher):  #164 (line in Coconut source)
                pass  #164 (line in Coconut source)
            else:  #164 (line in Coconut source)
                _coconut.match_must_be_total(sentinel)  #164 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Closer, 'Closer', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Refresher, 'Refresher', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        if _coconut.isinstance(sentinel, Closer):  #166 (line in Coconut source)
            action = _coconut.data_fields_tuple(_coconut.fields_of(Closer)(sentinel))[0]  #166 (line in Coconut source)
            return action  #166 (line in Coconut source)
        if _coconut.isinstance(sentinel, Refresher):  #167 (line in Coconut source)
            return IO.__pure__(())  #167 (line in Coconut source)


        raise _coconut.NotImplementedError  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    @_coconut_match_params('1 sentinel', {"sentinel": 'Sentinel', "return": 'IO[Unit]'})  #164 (line in Coconut source)
    def _closed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        if not _coconut_match_check_3:  #166 (line in Coconut source)
            if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Closer if TYPE_CHECKING or _coconut_type(Closer) is _coconut_type else _coconut_checkable(Closer)):  #166 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Closer, 'Closer', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_25[0]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_3 = True  #166 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #166 (line in Coconut source)
                        _coconut_match_check_3 = None  #166 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_24, Closer, 'Closer', 1, ())  #166 (line in Coconut source)
            if _coconut_match_check_3:  #166 (line in Coconut source)
                action = _coconut_match_set_name_action  #166 (line in Coconut source)

                return action  #166 (line in Coconut source)

        if not _coconut_match_check_3:  #167 (line in Coconut source)
            if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Refresher if TYPE_CHECKING or _coconut_type(Refresher) is _coconut_type else _coconut_checkable(Refresher)):  #167 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Refresher, 'Refresher', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_3 = True  #167 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #167 (line in Coconut source)
                        _coconut_match_check_3 = None  #167 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_26, Refresher, 'Refresher', 1, ())  #167 (line in Coconut source)
            if _coconut_match_check_3:  #167 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #167 (line in Coconut source)



        if not _coconut_match_check_3:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _closed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #164 (line in Coconut source)




if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def _refreshed(sentinel: Sentinel) -> IO[Unit]:  #170 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #170 (line in Coconut source)
            if _coconut.isinstance(sentinel, _coconut.unhandled_data_type(Refresher, 1)[0] or Refresher) or _coconut.isinstance(sentinel, _coconut.unhandled_data_type(Closer, 1)[0] or Closer):  #170 (line in Coconut source)
                pass  #170 (line in Coconut source)
            else:  #170 (line in Coconut source)
                _coconut.match_must_be_total(sentinel)  #170 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Refresher, 'Refresher', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Closer, 'Closer', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        if _coconut.isinstance(sentinel, Refresher):  #172 (line in Coconut source)
            action = _coconut.data_fields_tuple(_coconut.fields_of(Refresher)(sentinel))[0]  #172 (line in Coconut source)
            return action  #172 (line in Coconut source)
        if _coconut.isinstance(sentinel, Closer):  #173 (line in Coconut source)
            return IO.__pure__(())  #173 (line in Coconut source)


        raise _coconut.NotImplementedError  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('1 sentinel', {"sentinel": 'Sentinel', "return": 'IO[Unit]'})  #170 (line in Coconut source)
    def _refreshed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        if not _coconut_match_check_4:  #172 (line in Coconut source)
            if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Refresher if TYPE_CHECKING or _coconut_type(Refresher) is _coconut_type else _coconut_checkable(Refresher)):  #172 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Refresher, 'Refresher', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_29[0]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_4 = True  #172 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #172 (line in Coconut source)
                        _coconut_match_check_4 = None  #172 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_28, Refresher, 'Refresher', 1, ())  #172 (line in Coconut source)
            if _coconut_match_check_4:  #172 (line in Coconut source)
                action = _coconut_match_set_name_action  #172 (line in Coconut source)

                return action  #172 (line in Coconut source)

        if not _coconut_match_check_4:  #173 (line in Coconut source)
            if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Closer if TYPE_CHECKING or _coconut_type(Closer) is _coconut_type else _coconut_checkable(Closer)):  #173 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Closer, 'Closer', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_4 = True  #173 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #173 (line in Coconut source)
                        _coconut_match_check_4 = None  #173 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_30, Closer, 'Closer', 1, ())  #173 (line in Coconut source)
            if _coconut_match_check_4:  #173 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #173 (line in Coconut source)



        if not _coconut_match_check_4:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _refreshed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #170 (line in Coconut source)




@do  #176 (line in Coconut source)
@_coconut_lazy_annotated  #177 (line in Coconut source)
async def _file(  #177 (line in Coconut source)
    ctx: Context,  #178 (line in Coconut source)
    stream: Stream,  #179 (line in Coconut source)
    maker: IORef[TrailersMaker],  #180 (line in Coconut source)
    readAt: PositionRead,  #181 (line in Coconut source)
    sentinel: Sentinel,  #182 (line in Coconut source)
    offset: int,  #183 (line in Coconut source)
    end: int  #184 (line in Coconut source)
    ) -> IO[Unit]:  #185 (line in Coconut source)
    chunk = await readAt(offset, min(_PIECE, end - offset)) if offset < end else b""  #186 (line in Coconut source)
    if not chunk:  #187 (line in Coconut source)
        return _end(ctx, stream, maker)  #188 (line in Coconut source)
    await _refreshed(sentinel)  #189 (line in Coconut source)
    await _push(ctx, stream, maker, chunk)  #190 (line in Coconut source)
    return _file(ctx, stream, maker, readAt, sentinel, offset + len(chunk), end)  #191 (line in Coconut source)



_OPEN: Maybe[StreamTerminated] = Nothing()  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


@do  #197 (line in Coconut source)
@_coconut_lazy_annotated  #198 (line in Coconut source)
async def _streaming(  #198 (line in Coconut source)
    ctx: Context,  #199 (line in Coconut source)
    stream: Stream,  #200 (line in Coconut source)
    maker: IORef[TrailersMaker],  #201 (line in Coconut source)
    body: _coconut.typing.Callable[[OutBodyIface], IO[T.Any]]  #202 (line in Coconut source)
    ) -> IO[Unit]:  #203 (line in Coconut source)
    over = await newIORef(_OPEN)  #204 (line in Coconut source)
    await (  #205 (line in Coconut source)
        (finally_)(  #217 (line in Coconut source)
        body(OutBodyIface(  #206 (line in Coconut source)
            outBodyUnmask=ident,  #207 (line in Coconut source)
            outBodyPush=_coconut_partial(_pushing, ctx, stream, maker, over),  #208 (line in Coconut source)
            outBodyPushFinal=lambda builder:  #209 (line in Coconut source)
                ((seqM)(  #211 (line in Coconut source)
                (seqM)(  #212 (line in Coconut source)
                _pushing(ctx, stream, maker, over, builder),  #210 (line in Coconut source)
                writeIORef(over, Just(StreamPushedFinal()))),  #211 (line in Coconut source)
                _end(ctx, stream, maker))),  #212 (line in Coconut source)
            outBodyCancel=_coconut_partial(_cancel, ctx, stream, over),  #214 (line in Coconut source)
            outBodyFlush=IO.__pure__(()))),  #215 (line in Coconut source)
        _leave(over)))  #217 (line in Coconut source)
    return (  #219 (line in Coconut source)
        _end(ctx, stream, maker)  #220 (line in Coconut source)
        if await readIORef(over) == Just(StreamOutOfScope())  #221 (line in Coconut source)
        else IO.__pure__(()))  #222 (line in Coconut source)



@do  #226 (line in Coconut source)
@_coconut_lazy_annotated  #227 (line in Coconut source)
async def _leave(over: IORef[Maybe[StreamTerminated]]) -> IO[Unit]:  #227 (line in Coconut source)
    """Says that a body's function has returned, if nothing else has ended it."""  #228 (line in Coconut source)
    before = await readIORef(over)  #229 (line in Coconut source)
    return (  #230 (line in Coconut source)
        writeIORef(over, Just(StreamOutOfScope()))  #231 (line in Coconut source)
        if (isinstance)(before, Nothing)  #232 (line in Coconut source)
        else IO.__pure__(()))  #233 (line in Coconut source)



@do  #237 (line in Coconut source)
@_coconut_lazy_annotated  #238 (line in Coconut source)
async def _if_open(over: IORef[Maybe[StreamTerminated]]) -> IO[Unit]:  #238 (line in Coconut source)
    why = await readIORef(over)  #239 (line in Coconut source)
    return throwIO(why.x) if (isinstance)(why, Just) else IO.__pure__(())  #240 (line in Coconut source)



@do  #243 (line in Coconut source)
@_coconut_lazy_annotated  #244 (line in Coconut source)
async def _pushing(  #244 (line in Coconut source)
    ctx: Context,  #245 (line in Coconut source)
    stream: Stream,  #246 (line in Coconut source)
    maker: IORef[TrailersMaker],  #247 (line in Coconut source)
    over: IORef[Maybe[StreamTerminated]],  #248 (line in Coconut source)
    builder: Builder  #249 (line in Coconut source)
    ) -> IO[Unit]:  #250 (line in Coconut source)
    await _if_open(over)  #251 (line in Coconut source)
    return mapM_(_coconut_partial(_push, ctx, stream, maker), builder.chunks())  #252 (line in Coconut source)



@do  #255 (line in Coconut source)
@_coconut_lazy_annotated  #256 (line in Coconut source)
async def _cancel(  #256 (line in Coconut source)
    ctx: Context,  #257 (line in Coconut source)
    stream: Stream,  #258 (line in Coconut source)
    over: IORef[Maybe[StreamTerminated]],  #259 (line in Coconut source)
    why: Maybe[BaseException]  #260 (line in Coconut source)
    ) -> IO[Unit]:  #261 (line in Coconut source)
    await _if_open(over)  #262 (line in Coconut source)
    await writeIORef(over, Just(StreamCancelled()))  #263 (line in Coconut source)
    return atomically(  #264 (line in Coconut source)
        closeStream(ctx, stream, why.x, Just(InternalError))  #265 (line in Coconut source)
        if (isinstance)(why, Just)  #266 (line in Coconut source)
        else closeStream(ctx, stream, StreamCancelled(), Just(Cancel)))  #267 (line in Coconut source)


# Messages:



@_coconut_tco  #274 (line in Coconut source)
def sendHeader(  #274 (line in Coconut source)
    ctx: Context,  #275 (line in Coconut source)
    stream: Stream,  #276 (line in Coconut source)
    fields: TokenHeaderList,  #277 (line in Coconut source)
    content: Content,  #278 (line in Coconut source)
    isFirst: bool  #279 (line in Coconut source)
    ) -> STM[Unit]:  #280 (line in Coconut source)
    """Sends a header, and the body too, if it's all there."""  #281 (line in Coconut source)
    sid = stream.streamNumber  #282 (line in Coconut source)
    isWhole = (_coconut.isinstance)(content, Whole)  #283 (line in Coconut source)
    first = Fields(sid, fields, (_coconut.isinstance)(content, Empty), isFirst)  #284 (line in Coconut source)
    _coconut_where_size_0 = sum(_coconut.map(len, T.cast(T.Any, content).chunks)) if isWhole else 0  #292 (line in Coconut source)


    if isWhole:  #289 (line in Coconut source)
        return _coconut_tail_call_of(sendFields(ctx, first).__bind__(  #286 (line in Coconut source)
                lambda _: modifyTVar(ctx.outgoing, _coconut_partial(_with_body, sid, content))  #287 (line in Coconut source)
            ).__bind__)(lambda _: modifyTVar(stream.progress, _coconut.operator.methodcaller("_replace", queued=_coconut_where_size_0)))  #288 (line in Coconut source)
    return _coconut_tail_call_of(sendFields)(ctx, first)  #289 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendHeader)  #274 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def _with_body(sid: int, content: T.Any, out: Outgoing) -> Outgoing:  #295 (line in Coconut source)
    if sid not in out.bodies:  #296 (line in Coconut source)
        return out  #297 (line in Coconut source)
    body = Body(out.bodies[sid].window, content.chunks, Just(content.trailers))  #298 (line in Coconut source)
    return _coconut_tail_call_of(out._replace)(bodies=out.bodies | {sid: body})  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_body)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def sendPieces(ctx: Context, stream: Stream, content: Content) -> IO[T.Any]:  #302 (line in Coconut source)
    if (_coconut.isinstance)(content, Pieces):  #303 (line in Coconut source)
        return _coconut_tail_call_of(content.send)(ctx, stream)  #303 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendPieces)  #302 (line in Coconut source)


@do  #307 (line in Coconut source)
@_coconut_lazy_annotated  #308 (line in Coconut source)
async def _unless_over(ctx: Context, stream: Stream, stm: STM[Unit]) -> STM[Unit]:  #308 (line in Coconut source)
    progress = await readTVar(stream.progress)  #309 (line in Coconut source)
    _coconut_case_match_to_0 = progress.end  #310 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #311 (line in Coconut source)
    if TYPE_CHECKING:  #311 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #311 (line in Coconut source)
        err = _coconut.unmatched  #311 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #311 (line in Coconut source)
        _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        if _coconut_match_temp_32 is not None:  #311 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_match_temp_32[0]  #311 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_33, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #311 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                if _coconut_match_temp_34 is not None:  #311 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_34[0]  #311 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #311 (line in Coconut source)
    if _coconut_case_match_check_0:  #311 (line in Coconut source)
        err = _coconut_match_set_name_err  #311 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #311 (line in Coconut source)
        return throwSTM(err)  #312 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #313 (line in Coconut source)
        return stm  #314 (line in Coconut source)



@do  #317 (line in Coconut source)
@_coconut_lazy_annotated  #318 (line in Coconut source)
async def sendMessage(ctx: Context, stream: Stream, out: OutObj) -> IO[Unit]:  #318 (line in Coconut source)
    """Sends a whole message, and waits until it's sent."""  #319 (line in Coconut source)
    content = await prepared(ctx.config, out.outObjBody, out.outObjTrailers)  #320 (line in Coconut source)
    fields = tokenHeaders(out.outObjHeaders)  #321 (line in Coconut source)
    await atomically(  #322 (line in Coconut source)
        _unless_over(ctx, stream, sendHeader(ctx, stream, fields, content, False)))  #323 (line in Coconut source)
    await sendPieces(ctx, stream, content)  #325 (line in Coconut source)
    return atomically(untilSent(ctx, stream))  #326 (line in Coconut source)



@_coconut_tco  #329 (line in Coconut source)
def sendInformational(  #329 (line in Coconut source)
    ctx: Context,  #330 (line in Coconut source)
    stream: Stream,  #331 (line in Coconut source)
    fields: TokenHeaderList  #332 (line in Coconut source)
    ) -> IO[Unit]:  #333 (line in Coconut source)
    """Sends a header that isn't the message's."""  #334 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(_unless_over(  #335 (line in Coconut source)
        ctx, stream, sendFields(ctx, Fields(stream.streamNumber, fields))))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendInformational)  #329 (line in Coconut source)


def failed(ctx: Context, stream: Stream, err: BaseException) -> None:  #340 (line in Coconut source)
    """Resets a stream for which something went wrong on this side."""  #341 (line in Coconut source)
    unIO(atomically(closeStream(ctx, stream, err, Just(InternalError))))  #342 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(failed)  #340 (line in Coconut source)
