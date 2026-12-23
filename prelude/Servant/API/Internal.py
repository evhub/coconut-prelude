#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x26f122a0

# Compiled with Coconut version 3.4.0-post_dev31
# This file was compiled from ../../../prelude-source/Servant/API/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.API.Internal: what an API is made of. It's all exported by Servant.API.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev31', '39', True)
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



import types as _types  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #9 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import DELETE  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import GET  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import PATCH  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import POST  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import PUT  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import StdMethod  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import Query  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion as _HttpVersion  #12 (line in Coconut source)
from prelude.Network.Wai import Application  #13 (line in Coconut source)
from prelude.Network.Wai import SockAddr  #13 (line in Coconut source)
from prelude.Servant.API.ContentTypes import Accept  #14 (line in Coconut source)
from prelude.Servant.API.ContentTypes import ContentTypes  #14 (line in Coconut source)
from prelude.Servant.API.ContentTypes import NoContent  #14 (line in Coconut source)
from prelude.Servant.API.Modifiers import Lenient  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Modifiers  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Optional  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Required  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Strict  #15 (line in Coconut source)
from prelude.Servant.Internal import ClientM  #16 (line in Coconut source)
from prelude.Servant.Internal import Handler  #16 (line in Coconut source)
from prelude.Servant.Internal import Response  #16 (line in Coconut source)
import prelude.Data.Vault.Lazy as _Vault  #17 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    _None = _coconut.TypeAliasType("_None", '(_coconut.typing.Tuple[()])')  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _None = _coconut_type_alias('_None', '(_coconut.typing.Tuple[()])', _coconut.globals())  #19 (line in Coconut source)


# APIs:


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_Ss_0 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_0")  #39 (line in Coconut source)
_coconut_typevar_Cs_0 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_0")  #39 (line in Coconut source)
_coconut_typevar_S2_0 = _coconut.typing.TypeVar("_coconut_typevar_S2_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_C2_0 = _coconut.typing.TypeVar("_coconut_typevar_C2_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_S2_1 = _coconut.typing.TypeVar("_coconut_typevar_S2_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_C2_1 = _coconut.typing.TypeVar("_coconut_typevar_C2_1", infer_variance=True)  #44 (line in Coconut source)
class Api(_coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_C_0]):  #24 (line in Coconut source)
    """
    An API, whose server is an S, and whose client is a C: Haskell's ServerT api
    Handler and Client ClientM api.

    A route's are functions of its arguments, in the order they're written, to
    a Handler and to a ClientM. For several APIs, they're tuples.
    """  #31 (line in Coconut source)

    def _served_by(self, _: _coconut_typevar_S_0, /) -> None:  #33 (line in Coconut source)
        """(For type checkers: whatever is a server for this has to be an S.)"""  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __rtruediv__(self, path: str) -> Api[_coconut_typevar_S_0, _coconut_typevar_C_0]:  #36 (line in Coconut source)
        return _coconut_tail_call_of(T.cast)(T.Any, Under(_parts(path), self))  #36 (line in Coconut source)


    @T.overload  #38 (line in Coconut source)
    def __or__(  #39 (line in Coconut source)
        self: Several[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_0]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_0]]], other: Api[_coconut_typevar_S2_0, _coconut_typevar_C2_0]  #40 (line in Coconut source)
        ) -> Several[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_0], _coconut_typevar_S2_0], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_0], _coconut_typevar_C2_0]]:  #41 (line in Coconut source)
        ...  #39 (line in Coconut source)


    @T.overload  #43 (line in Coconut source)
    def __or__(self, other: Api[_coconut_typevar_S2_1, _coconut_typevar_C2_1]) -> Several[(_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_S2_1]), (_coconut.typing.Tuple[_coconut_typevar_C_0, _coconut_typevar_C2_1])]:  #44 (line in Coconut source)
        ...  #44 (line in Coconut source)


    def __or__(self, other: T.Any) -> T.Any:  #46 (line in Coconut source)
        return Several((*self.apis, other) if (isinstance)(self, Several) else (self, other))  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #47 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)
class Endpoint(Api[T.Callable[[], Handler[_coconut_typevar_A_0]], T.Callable[[], ClientM[_coconut_typevar_A_0]]], _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
    """What comes at the end of a route, and says what it results in."""  #51 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    class _coconut_data_fields_Several(_coconut.typing.Tuple['T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_C_1]):  #54 (line in Coconut source)
        __match_args__ = ('apis',)  #54 (line in Coconut source)
        def __new__(cls, apis: 'T.Tuple[T.Any, ...]') -> 'Several[_coconut.typing.Any, _coconut.typing.Any]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def apis(self) -> 'T.Tuple[T.Any, ...]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    class _coconut_data_fields_Several(_coconut.typing.NamedTuple("Several", [("apis", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_C_1]):  #54 (line in Coconut source)
        __slots__ = ()  #54 (line in Coconut source)
class Several(_coconut_data_fields_Several[_coconut_typevar_S_1, _coconut_typevar_C_1], Api[_coconut_typevar_S_1, _coconut_typevar_C_1], _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_C_1]):  #54 (line in Coconut source)
    """
    data a :<|> b = a :<|> b
    -- one API or another, written as a | b (or a | b | c, whose server is a
    --  tuple of three)
    """  #59 (line in Coconut source)


    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('apis',)  #54 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        apis: T.Tuple[T.Any, ...]  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (apis,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('apis',))  #54 (line in Coconut source)

_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #62 (line in Coconut source)
if TYPE_CHECKING:  #62 (line in Coconut source)
    class _coconut_data_fields_Under(_coconut.typing.Tuple['T.Tuple[T.Any, ...]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_C_2]):  #62 (line in Coconut source)
        __match_args__ = ('path', 'api')  #62 (line in Coconut source)
        def __new__(cls, path: 'T.Tuple[T.Any, ...]', api: 'T.Any') -> 'Under[_coconut.typing.Any, _coconut.typing.Any]':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def path(self) -> 'T.Tuple[T.Any, ...]':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def api(self) -> 'T.Any':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    class _coconut_data_fields_Under(_coconut.typing.NamedTuple("Under", [("path", 'T.Tuple[T.Any, ...]'), ("api", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_C_2]):  #62 (line in Coconut source)
        __slots__ = ()  #62 (line in Coconut source)
class Under(_coconut_data_fields_Under[_coconut_typevar_S_2, _coconut_typevar_C_2], Api[_coconut_typevar_S_2, _coconut_typevar_C_2], _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_C_2]):  #62 (line in Coconut source)
    """
    data path :> api
    -- an API with something before it, written as path / api
    """  #66 (line in Coconut source)


# What can come before an endpoint:


    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('path', 'api')  #62 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        path: T.Tuple[T.Any, ...]  #62 (line in Coconut source)
        api: T.Any  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, api,) = _coconut.data_field_getters(2)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'api'))  #62 (line in Coconut source)

_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_Ss_1 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_1")  # pyright: ignore[reportOverlappingOverload]  #87 (line in Coconut source)
_coconut_typevar_Cs_1 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_1")  # pyright: ignore[reportOverlappingOverload]  #87 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #87 (line in Coconut source)
_coconut_typevar_S2_2 = _coconut.typing.TypeVar("_coconut_typevar_S2_2", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #92 (line in Coconut source)
_coconut_typevar_C2_2 = _coconut.typing.TypeVar("_coconut_typevar_C2_2", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #92 (line in Coconut source)
_coconut_typevar_Ss_2 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_2")  # pyright: ignore[reportOverlappingOverload]  #97 (line in Coconut source)
_coconut_typevar_S2_3 = _coconut.typing.TypeVar("_coconut_typevar_S2_3", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #97 (line in Coconut source)
_coconut_typevar_C2_3 = _coconut.typing.TypeVar("_coconut_typevar_C2_3", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #97 (line in Coconut source)
_coconut_typevar_Cs_2 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_2")  # pyright: ignore[reportOverlappingOverload]  #102 (line in Coconut source)
_coconut_typevar_S2_4 = _coconut.typing.TypeVar("_coconut_typevar_S2_4", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #102 (line in Coconut source)
_coconut_typevar_C2_4 = _coconut.typing.TypeVar("_coconut_typevar_C2_4", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #102 (line in Coconut source)
_coconut_typevar_Ss_3 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_3")  #107 (line in Coconut source)
_coconut_typevar_Cs_3 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_3")  #107 (line in Coconut source)
_coconut_typevar_S2_5 = _coconut.typing.TypeVar("_coconut_typevar_S2_5", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_C2_5 = _coconut.typing.TypeVar("_coconut_typevar_C2_5", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_Ss_4 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_4")  #115 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_Ss_5 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_5")  #118 (line in Coconut source)
_coconut_typevar_Cs_4 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_4")  #118 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #118 (line in Coconut source)
class Combinator(_coconut.typing.Generic[_coconut_typevar_S_3, _coconut_typevar_C_3]):  #72 (line in Coconut source)
    """
    A part of a route that isn't its end. S and C are tuples of the types of the
    arguments that a server and a client have for it (none, or one). A new one
    is a subclass that has these numbers, and the methods that Servant.Server,
    Servant.Client, and Servant.Links ask for.
    """  #78 (line in Coconut source)

    serverArgs: int = 1  #80 (line in Coconut source)
    clientArgs: int = 1  #81 (line in Coconut source)
    linkArgs: int = 0  #82 (line in Coconut source)

    def __rtruediv__(self, path: str) -> Combinator[_coconut_typevar_S_3, _coconut_typevar_C_3]:  #84 (line in Coconut source)
        return Steps((*_parts(path), *_parts(self)))  #84 (line in Coconut source)


    @T.overload  #86 (line in Coconut source)
    def __truediv__(self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_1]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_1]]], other: Endpoint[_coconut_typevar_A_1]) -> Api[T.Callable[[*_coconut_typevar_Ss_1,], Handler[_coconut_typevar_A_1]], T.Callable[[*_coconut_typevar_Cs_1,], ClientM[_coconut_typevar_A_1]]]:  # pyright: ignore[reportOverlappingOverload]  #87 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #87 (line in Coconut source)


    @T.overload  #91 (line in Coconut source)
    def __truediv__(self: Combinator[_None, _None], other: Api[_coconut_typevar_S2_2, _coconut_typevar_C2_2]) -> Api[_coconut_typevar_S2_2, _coconut_typevar_C2_2]:  # pyright: ignore[reportOverlappingOverload]  #92 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #92 (line in Coconut source)


    @T.overload  #96 (line in Coconut source)
    def __truediv__(self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_2]], _None], other: Api[_coconut_typevar_S2_3, _coconut_typevar_C2_3]) -> Api[T.Callable[[*_coconut_typevar_Ss_2,], _coconut_typevar_S2_3], _coconut_typevar_C2_3]:  # pyright: ignore[reportOverlappingOverload]  #97 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #97 (line in Coconut source)


    @T.overload  #101 (line in Coconut source)
    def __truediv__(self: Combinator[_None, T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_2]]], other: Api[_coconut_typevar_S2_4, _coconut_typevar_C2_4]) -> Api[_coconut_typevar_S2_4, T.Callable[[*_coconut_typevar_Cs_2,], _coconut_typevar_C2_4]]:  # pyright: ignore[reportOverlappingOverload]  #102 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #102 (line in Coconut source)


    @T.overload  #106 (line in Coconut source)
    def __truediv__(  #107 (line in Coconut source)
        self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_3]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_3]]], other: Api[_coconut_typevar_S2_5, _coconut_typevar_C2_5]  #108 (line in Coconut source)
        ) -> Api[T.Callable[[*_coconut_typevar_Ss_3,], _coconut_typevar_S2_5], T.Callable[[*_coconut_typevar_Cs_3,], _coconut_typevar_C2_5]]:  #109 (line in Coconut source)
        ...  #107 (line in Coconut source)


    @T.overload  #111 (line in Coconut source)
    def __truediv__(self, other: _coconut.typing.Union[str, Combinator[_None, _None]]) -> Combinator[_coconut_typevar_S_3, _coconut_typevar_C_3]:  #112 (line in Coconut source)
        ...  #112 (line in Coconut source)


    @T.overload  #114 (line in Coconut source)
    def __truediv__(self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_4]], _coconut_typevar_C_3], other: Combinator[(_coconut.typing.Tuple[_coconut_typevar_A_2,]), _None]) -> Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_4], _coconut_typevar_A_2], _coconut_typevar_C_3]:  #115 (line in Coconut source)
        ...  #115 (line in Coconut source)


    @T.overload  #117 (line in Coconut source)
    def __truediv__(  #118 (line in Coconut source)
        self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_5]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_4]]], other: Combinator[(_coconut.typing.Tuple[_coconut_typevar_A_3,]), (_coconut.typing.Tuple[_coconut_typevar_B_0,])]  #119 (line in Coconut source)
        ) -> Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_5], _coconut_typevar_A_3], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_4], _coconut_typevar_B_0]]:  #120 (line in Coconut source)
        ...  #118 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> T.Any:  #122 (line in Coconut source)
        return Under(_parts(self), other) if (isinstance)(other, Api) else Steps((*_parts(self), *_parts(other)))  #123 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #123 (line in Coconut source)

_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #126 (line in Coconut source)
if TYPE_CHECKING:  #126 (line in Coconut source)
    class _coconut_data_fields_Steps(_coconut.typing.Tuple['T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #126 (line in Coconut source)
        __match_args__ = ('parts',)  #126 (line in Coconut source)
        def __new__(cls, parts: 'T.Tuple[T.Any, ...]') -> 'Steps[_coconut.typing.Any, _coconut.typing.Any]':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def parts(self) -> 'T.Tuple[T.Any, ...]':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    class _coconut_data_fields_Steps(_coconut.typing.NamedTuple("Steps", [("parts", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #126 (line in Coconut source)
        __slots__ = ()  #126 (line in Coconut source)
class Steps(_coconut_data_fields_Steps[_coconut_typevar_S_4, _coconut_typevar_C_4], Combinator[_coconut_typevar_S_4, _coconut_typevar_C_4], _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #126 (line in Coconut source)
    """Several parts of a route."""  #127 (line in Coconut source)


    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('parts',)  #126 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #126 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #126 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        parts: T.Tuple[T.Any, ...]  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #126 (line in Coconut source)

if TYPE_CHECKING:  #130 (line in Coconut source)
    def _parts(path: T.Any) -> T.Tuple[T.Any, ...]:  #130 (line in Coconut source)
        """What a path is made of: names, and combinators."""  #130 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    @_coconut_match_params('0 path', {"path": 'T.Any', "return": 'T.Tuple[T.Any, ...]'})  #130 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        """What a path is made of: names, and combinators."""  #130 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        if TYPE_CHECKING:  #130 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #130 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #130 (line in Coconut source)
        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #133 (line in Coconut source)
                path = _coconut_sentinel  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #133 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #133 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_0  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                path = _coconut_match_set_name_path  #133 (line in Coconut source)

                return tuple((name for name in path.split("/") if name))  #133 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #134 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_sentinel  #134 (line in Coconut source)
                parts = _coconut_sentinel  #134 (line in Coconut source)
            if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Steps):  #134 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_1, Steps, 'Steps', 1)  #134 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_2[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #134 (line in Coconut source)

                return parts  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #135 (line in Coconut source)
                path = _coconut_sentinel  #135 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #135 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_3  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                path = _coconut_match_set_name_path  #135 (line in Coconut source)

                return (path,)  #135 (line in Coconut source)



        if _coconut_match_check_0 is False:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts:', _coconut_match_args)  #130 (line in Coconut source)




_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #138 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #138 (line in Coconut source)
if TYPE_CHECKING:  #138 (line in Coconut source)
    class _coconut_data_fields_CaptureOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #138 (line in Coconut source)
        __match_args__ = ('mods', 'captureName', 'captureType')  #138 (line in Coconut source)
        def __new__(cls, mods: 'Modifiers', captureName: 'str', captureType: 'T.Any') -> 'CaptureOf[_coconut.typing.Any, _coconut.typing.Any]':  #138 (line in Coconut source)
            raise _coconut.NotImplementedError()  #138 (line in Coconut source)
        @_coconut.property  #138 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #138 (line in Coconut source)
            raise _coconut.NotImplementedError()  #138 (line in Coconut source)
        @_coconut.property  #138 (line in Coconut source)
        def captureName(self) -> 'str':  #138 (line in Coconut source)
            raise _coconut.NotImplementedError()  #138 (line in Coconut source)
        @_coconut.property  #138 (line in Coconut source)
        def captureType(self) -> 'T.Any':  #138 (line in Coconut source)
            raise _coconut.NotImplementedError()  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    class _coconut_data_fields_CaptureOf(_coconut.typing.NamedTuple("CaptureOf", [("mods", 'Modifiers'), ("captureName", 'str'), ("captureType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #138 (line in Coconut source)
        __slots__ = ()  #138 (line in Coconut source)
class CaptureOf(_coconut_data_fields_CaptureOf[_coconut_typevar_S_5, _coconut_typevar_C_5], Combinator[_coconut_typevar_S_5, _coconut_typevar_C_5], _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #138 (line in Coconut source)
    """
    data Capture' mods sym a
    -- what a Capture is
    """  #142 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('mods', 'captureName', 'captureType')  #138 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        mods: Modifiers  #138 (line in Coconut source)
        captureName: str  #138 (line in Coconut source)
        captureType: T.Any  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, captureName, captureType,) = _coconut.data_field_getters(3)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    linkArgs = 1  #143 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'captureName', 'captureType'))  #143 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #146 (line in Coconut source)

def Capture(name: str, tp: T.Type[_coconut_typevar_A_4]) -> CaptureOf[(_coconut.typing.Tuple[_coconut_typevar_A_4,]), (_coconut.typing.Tuple[_coconut_typevar_A_4,])]:  #146 (line in Coconut source)
    """
    type Capture = Capture' '[] :: Symbol -> Type -> Type
    -- part of the path, by way of Web.HttpApiData: "users" / Capture("id", int)
    """  #150 (line in Coconut source)
    return CaptureOf([], name, tp)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture)  #146 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #154 (line in Coconut source)

def Capture_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Lenient], T.Type[Required]])], name: str, tp: T.Type[_coconut_typevar_A_5]) -> CaptureOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_5],]), (_coconut.typing.Tuple[_coconut_typevar_A_5,])]:  #154 (line in Coconut source)
    """
    data Capture' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    -- Capture_([Lenient], "id", int) is an Either, for a handler that wants to
    --  know about the ones that can't be parsed (which no other route gets)
    """  #159 (line in Coconut source)
    return CaptureOf(mods, name, tp)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture_)  #154 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #163 (line in Coconut source)
if TYPE_CHECKING:  #163 (line in Coconut source)
    class _coconut_data_fields_CaptureAll(_coconut.typing.Tuple['str', 'T.Type[_coconut_typevar_A_6]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #163 (line in Coconut source)
        __match_args__ = ('captureName', 'captureType')  #163 (line in Coconut source)
        def __new__(cls,  #163 (line in Coconut source)
            captureName: 'str', captureType: 'T.Type[_coconut_typevar_A_6]'):  #164 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #163 (line in Coconut source)
        @_coconut.property  #163 (line in Coconut source)
        def captureName(self) -> 'str':  #163 (line in Coconut source)
            raise _coconut.NotImplementedError()  #163 (line in Coconut source)
        @_coconut.property  #163 (line in Coconut source)
        def captureType(self) -> 'T.Type[_coconut_typevar_A_6]':  #163 (line in Coconut source)
            raise _coconut.NotImplementedError()  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    class _coconut_data_fields_CaptureAll(_coconut.typing.NamedTuple("CaptureAll", [("captureName", 'str'), ("captureType", 'T.Type[_coconut_typevar_A_6]')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #163 (line in Coconut source)
        __slots__ = ()  #163 (line in Coconut source)
class CaptureAll(_coconut_data_fields_CaptureAll[_coconut_typevar_A_6],  #163 (line in Coconut source)
    Combinator[T.Tuple[T.Sequence[_coconut_typevar_A_6]], T.Tuple[T.Sequence[_coconut_typevar_A_6]]], _coconut.typing.Generic[_coconut_typevar_A_6]):  #165 (line in Coconut source)
    """
    data CaptureAll (sym :: Symbol) (a :: Type)
    -- all of the rest of the path
    """  #169 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('captureName', 'captureType')  #163 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #163 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #163 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        captureName: str  #163 (line in Coconut source)
        captureType: T.Type[_coconut_typevar_A_6]  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captureName, captureType,) = _coconut.data_field_getters(2)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    linkArgs = 1  #170 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captureName', 'captureType'))  #170 (line in Coconut source)

_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #173 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #173 (line in Coconut source)
if TYPE_CHECKING:  #173 (line in Coconut source)
    class _coconut_data_fields_QueryParamOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #173 (line in Coconut source)
        __match_args__ = ('mods', 'paramName', 'paramType')  #173 (line in Coconut source)
        def __new__(cls, mods: 'Modifiers', paramName: 'str', paramType: 'T.Any') -> 'QueryParamOf[_coconut.typing.Any, _coconut.typing.Any]':  #173 (line in Coconut source)
            raise _coconut.NotImplementedError()  #173 (line in Coconut source)
        @_coconut.property  #173 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #173 (line in Coconut source)
            raise _coconut.NotImplementedError()  #173 (line in Coconut source)
        @_coconut.property  #173 (line in Coconut source)
        def paramName(self) -> 'str':  #173 (line in Coconut source)
            raise _coconut.NotImplementedError()  #173 (line in Coconut source)
        @_coconut.property  #173 (line in Coconut source)
        def paramType(self) -> 'T.Any':  #173 (line in Coconut source)
            raise _coconut.NotImplementedError()  #173 (line in Coconut source)
else:  #173 (line in Coconut source)
    class _coconut_data_fields_QueryParamOf(_coconut.typing.NamedTuple("QueryParamOf", [("mods", 'Modifiers'), ("paramName", 'str'), ("paramType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #173 (line in Coconut source)
        __slots__ = ()  #173 (line in Coconut source)
class QueryParamOf(_coconut_data_fields_QueryParamOf[_coconut_typevar_S_6, _coconut_typevar_C_6], Combinator[_coconut_typevar_S_6, _coconut_typevar_C_6], _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #173 (line in Coconut source)
    """
    data QueryParam' mods sym a
    -- what a QueryParam is
    """  #177 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('mods', 'paramName', 'paramType')  #173 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #173 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #173 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        mods: Modifiers  #173 (line in Coconut source)
        paramName: str  #173 (line in Coconut source)
        paramType: T.Any  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, paramName, paramType,) = _coconut.data_field_getters(3)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    linkArgs = 1  #178 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'paramName', 'paramType'))  #178 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #181 (line in Coconut source)

def QueryParam(name: str, tp: T.Type[_coconut_typevar_A_7]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_7],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_7],])]:  #181 (line in Coconut source)
    """
    type QueryParam = QueryParam' '[Optional, Strict]
    -- ?name=value, or nothing if it isn't there
    """  #185 (line in Coconut source)
    return QueryParamOf([Optional, Strict], name, tp)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam)  #181 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #189 (line in Coconut source)

@T.overload  #189 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict]])], name: str, tp: T.Type[_coconut_typevar_A_8]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_8],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_8],])]:  # pyright: ignore[reportOverlappingOverload]  #190 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #189 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #191 (line in Coconut source)

@T.overload  #191 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict]])], name: str, tp: T.Type[_coconut_typevar_A_9]) -> QueryParamOf[(_coconut.typing.Tuple[_coconut_typevar_A_9,]), (_coconut.typing.Tuple[_coconut_typevar_A_9,])]:  #192 (line in Coconut source)
    ...  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #191 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #193 (line in Coconut source)

@T.overload  #193 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], T.Type[Lenient]])], name: str, tp: T.Type[_coconut_typevar_A_10]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[Either[str, _coconut_typevar_A_10]],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_10],])]:  #194 (line in Coconut source)
    ...  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #193 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #195 (line in Coconut source)

@T.overload  #195 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], T.Type[Lenient]])], name: str, tp: T.Type[_coconut_typevar_A_11]) -> QueryParamOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_11],]), (_coconut.typing.Tuple[_coconut_typevar_A_11,])]:  #196 (line in Coconut source)
    ...  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #195 (line in Coconut source)


def QueryParam_(mods: T.Any, name: str, tp: T.Any) -> T.Any:  #199 (line in Coconut source)
    """
    data QueryParam' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    -- QueryParam_([Required], "page", int) is an int (see Servant.API.Modifiers)
    """  #203 (line in Coconut source)
    return QueryParamOf(mods, name, tp)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #199 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #207 (line in Coconut source)
if TYPE_CHECKING:  #207 (line in Coconut source)
    class _coconut_data_fields_QueryParams(_coconut.typing.Tuple['str', 'T.Type[_coconut_typevar_A_12]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_12]):  #207 (line in Coconut source)
        __match_args__ = ('paramName', 'paramType')  #207 (line in Coconut source)
        def __new__(cls,  #207 (line in Coconut source)
            paramName: 'str', paramType: 'T.Type[_coconut_typevar_A_12]'):  #208 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #207 (line in Coconut source)
        @_coconut.property  #207 (line in Coconut source)
        def paramName(self) -> 'str':  #207 (line in Coconut source)
            raise _coconut.NotImplementedError()  #207 (line in Coconut source)
        @_coconut.property  #207 (line in Coconut source)
        def paramType(self) -> 'T.Type[_coconut_typevar_A_12]':  #207 (line in Coconut source)
            raise _coconut.NotImplementedError()  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    class _coconut_data_fields_QueryParams(_coconut.typing.NamedTuple("QueryParams", [("paramName", 'str'), ("paramType", 'T.Type[_coconut_typevar_A_12]')]), _coconut.typing.Generic[_coconut_typevar_A_12]):  #207 (line in Coconut source)
        __slots__ = ()  #207 (line in Coconut source)
class QueryParams(_coconut_data_fields_QueryParams[_coconut_typevar_A_12],  #207 (line in Coconut source)
    Combinator[T.Tuple[T.Sequence[_coconut_typevar_A_12]], T.Tuple[T.Sequence[_coconut_typevar_A_12]]], _coconut.typing.Generic[_coconut_typevar_A_12]):  #209 (line in Coconut source)
    """
    data QueryParams (sym :: Symbol) (a :: Type)
    -- all of ?name=value&name=value (or name[]=value)
    """  #213 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ('paramName', 'paramType')  #207 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #207 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #207 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        paramName: str  #207 (line in Coconut source)
        paramType: T.Type[_coconut_typevar_A_12]  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName, paramType,) = _coconut.data_field_getters(2)  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)
    linkArgs = 1  #214 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName', 'paramType'))  #214 (line in Coconut source)

class QueryFlag(_coconut.typing.NamedTuple("QueryFlag", [("paramName", 'str')]), Combinator[T.Tuple[bool], T.Tuple[bool]]):  #217 (line in Coconut source)
    """
    data QueryFlag (sym :: Symbol)
    -- whether there's a ?name (without a value, or with "true" or "1")
    """  #221 (line in Coconut source)
    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ('paramName',)  #217 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #217 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #217 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        paramName: str  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName,) = _coconut.data_field_getters(1)  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)
    linkArgs = 1  #222 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName',))  #222 (line in Coconut source)

class QueryString(_coconut.collections.namedtuple("QueryString", ()), Combinator[T.Tuple[Query], T.Tuple[Query]]):  #225 (line in Coconut source)
    """
    data QueryString
    -- all of the query string, whatever is in it
    """  #229 (line in Coconut source)


    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ()  #225 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #225 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #225 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)

_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #232 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #232 (line in Coconut source)
if TYPE_CHECKING:  #232 (line in Coconut source)
    class _coconut_data_fields_HeaderOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #232 (line in Coconut source)
        __match_args__ = ('mods', 'headerName', 'headerType')  #232 (line in Coconut source)
        def __new__(cls, mods: 'Modifiers', headerName: 'str', headerType: 'T.Any') -> 'HeaderOf[_coconut.typing.Any, _coconut.typing.Any]':  #232 (line in Coconut source)
            raise _coconut.NotImplementedError()  #232 (line in Coconut source)
        @_coconut.property  #232 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #232 (line in Coconut source)
            raise _coconut.NotImplementedError()  #232 (line in Coconut source)
        @_coconut.property  #232 (line in Coconut source)
        def headerName(self) -> 'str':  #232 (line in Coconut source)
            raise _coconut.NotImplementedError()  #232 (line in Coconut source)
        @_coconut.property  #232 (line in Coconut source)
        def headerType(self) -> 'T.Any':  #232 (line in Coconut source)
            raise _coconut.NotImplementedError()  #232 (line in Coconut source)
else:  #232 (line in Coconut source)
    class _coconut_data_fields_HeaderOf(_coconut.typing.NamedTuple("HeaderOf", [("mods", 'Modifiers'), ("headerName", 'str'), ("headerType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #232 (line in Coconut source)
        __slots__ = ()  #232 (line in Coconut source)
class HeaderOf(_coconut_data_fields_HeaderOf[_coconut_typevar_S_7, _coconut_typevar_C_7], Combinator[_coconut_typevar_S_7, _coconut_typevar_C_7], _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #232 (line in Coconut source)
    """
    data Header' mods sym a
    -- what a Header is
    """  #236 (line in Coconut source)


    __slots__ = ()  #232 (line in Coconut source)
    _coconut_is_data = True  #232 (line in Coconut source)
    __match_args__ = ('mods', 'headerName', 'headerType')  #232 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #232 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #232 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #232 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #232 (line in Coconut source)
    def __eq__(self, other):  #232 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #232 (line in Coconut source)
    def __hash__(self):  #232 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #232 (line in Coconut source)
    if not TYPE_CHECKING:  #232 (line in Coconut source)
        mods: Modifiers  #232 (line in Coconut source)
        headerName: str  #232 (line in Coconut source)
        headerType: T.Any  #232 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #232 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #232 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #232 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #232 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #232 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, headerName, headerType,) = _coconut.data_field_getters(3)  #232 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #232 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'headerName', 'headerType'))  #232 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #239 (line in Coconut source)

def Header(name: str, tp: T.Type[_coconut_typevar_A_13]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_13],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_13],])]:  #239 (line in Coconut source)
    """
    type Header = Header' '[Optional, Strict]
    -- a header of the request, or nothing if it isn't there
    """  #243 (line in Coconut source)
    return HeaderOf([Optional, Strict], name, tp)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header)  #239 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #247 (line in Coconut source)

@T.overload  #247 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict]])], name: str, tp: T.Type[_coconut_typevar_A_14]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_14],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_14],])]:  # pyright: ignore[reportOverlappingOverload]  #248 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #248 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #247 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #249 (line in Coconut source)

@T.overload  #249 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict]])], name: str, tp: T.Type[_coconut_typevar_A_15]) -> HeaderOf[(_coconut.typing.Tuple[_coconut_typevar_A_15,]), (_coconut.typing.Tuple[_coconut_typevar_A_15,])]:  #250 (line in Coconut source)
    ...  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #249 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #251 (line in Coconut source)

@T.overload  #251 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], T.Type[Lenient]])], name: str, tp: T.Type[_coconut_typevar_A_16]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[Either[str, _coconut_typevar_A_16]],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_16],])]:  #252 (line in Coconut source)
    ...  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #251 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #253 (line in Coconut source)

@T.overload  #253 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], T.Type[Lenient]])], name: str, tp: T.Type[_coconut_typevar_A_17]) -> HeaderOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_17],]), (_coconut.typing.Tuple[_coconut_typevar_A_17,])]:  #254 (line in Coconut source)
    ...  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #253 (line in Coconut source)


def Header_(mods: T.Any, name: str, tp: T.Any) -> T.Any:  #257 (line in Coconut source)
    """
    data Header' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    """  #260 (line in Coconut source)
    return HeaderOf(mods, name, tp)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #257 (line in Coconut source)


class Host(_coconut.typing.NamedTuple("Host", [("hostName", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #264 (line in Coconut source)
    """
    data Host (sym :: Symbol)
    -- only for requests to this host
    """  #268 (line in Coconut source)
    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ('hostName',)  #264 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #264 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #264 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        hostName: str  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hostName,) = _coconut.data_field_getters(1)  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)
    serverArgs = 0  #269 (line in Coconut source)
    clientArgs = 0  #270 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hostName',))  #270 (line in Coconut source)

_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #273 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #273 (line in Coconut source)
if TYPE_CHECKING:  #273 (line in Coconut source)
    class _coconut_data_fields_ReqBodyOf(_coconut.typing.Tuple['Modifiers', 'ContentTypes', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #273 (line in Coconut source)
        __match_args__ = ('mods', 'contentTypes', 'bodyType')  #273 (line in Coconut source)
        def __new__(cls, mods: 'Modifiers', contentTypes: 'ContentTypes', bodyType: 'T.Any') -> 'ReqBodyOf[_coconut.typing.Any, _coconut.typing.Any]':  #273 (line in Coconut source)
            raise _coconut.NotImplementedError()  #273 (line in Coconut source)
        @_coconut.property  #273 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #273 (line in Coconut source)
            raise _coconut.NotImplementedError()  #273 (line in Coconut source)
        @_coconut.property  #273 (line in Coconut source)
        def contentTypes(self) -> 'ContentTypes':  #273 (line in Coconut source)
            raise _coconut.NotImplementedError()  #273 (line in Coconut source)
        @_coconut.property  #273 (line in Coconut source)
        def bodyType(self) -> 'T.Any':  #273 (line in Coconut source)
            raise _coconut.NotImplementedError()  #273 (line in Coconut source)
else:  #273 (line in Coconut source)
    class _coconut_data_fields_ReqBodyOf(_coconut.typing.NamedTuple("ReqBodyOf", [("mods", 'Modifiers'), ("contentTypes", 'ContentTypes'), ("bodyType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #273 (line in Coconut source)
        __slots__ = ()  #273 (line in Coconut source)
class ReqBodyOf(_coconut_data_fields_ReqBodyOf[_coconut_typevar_S_8, _coconut_typevar_C_8], Combinator[_coconut_typevar_S_8, _coconut_typevar_C_8], _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #273 (line in Coconut source)
    """
    data ReqBody' mods contentTypes a
    -- what a ReqBody is
    """  #277 (line in Coconut source)


    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ('mods', 'contentTypes', 'bodyType')  #273 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #273 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #273 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        mods: Modifiers  #273 (line in Coconut source)
        contentTypes: ContentTypes  #273 (line in Coconut source)
        bodyType: T.Any  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, contentTypes, bodyType,) = _coconut.data_field_getters(3)  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'contentTypes', 'bodyType'))  #273 (line in Coconut source)

if TYPE_CHECKING:  #280 (line in Coconut source)
    _coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #280 (line in Coconut source)
    @_coconut.typing.overload  #280 (line in Coconut source)
    def ReqBody(ctypes: ContentTypes, tp: T.Type[_coconut_typevar_A_18]) -> ReqBodyOf[(_coconut.typing.Tuple[_coconut_typevar_A_18,]), (_coconut.typing.Tuple[_coconut_typevar_A_18,])]:  #280 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #280 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #280 (line in Coconut source)
    @_coconut.typing.overload  #280 (line in Coconut source)
    def ReqBody(ctypes: ContentTypes, tp: T.Any) -> ReqBodyOf[(_coconut.typing.Tuple[T.Any,]), (_coconut.typing.Tuple[T.Any,])]:  #280 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #280 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #280 (line in Coconut source)
    def ReqBody(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #280 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #280 (line in Coconut source)
else:  #280 (line in Coconut source)
    @_coconut_match_params('0 ctypes, tp')  #280 (line in Coconut source)
    def ReqBody(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #280 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #280 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #280 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #280 (line in Coconut source)
        if not _coconut_match_check_1:  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_sentinel  #287 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #287 (line in Coconut source)
                ctypes = _coconut_sentinel  #287 (line in Coconut source)
                tp = _coconut_sentinel  #287 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctypes")  #287 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #287 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_match_temp_4  #287 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #287 (line in Coconut source)
                if not _coconut_match_kwargs:  #287 (line in Coconut source)
                    _coconut_match_check_1 = True  #287 (line in Coconut source)
            if _coconut_match_check_1:  #287 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #287 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #287 (line in Coconut source)

                return ReqBodyOf([Required, Strict], ctypes, tp)  #287 (line in Coconut source)



        if _coconut_match_check_1 is False:  #280 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ReqBody[A]:', _coconut_match_args)  #280 (line in Coconut source)




_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #290 (line in Coconut source)

def ReqBody_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Lenient], T.Type[Required]])], ctypes: ContentTypes, tp: T.Type[_coconut_typevar_A_19]) -> ReqBodyOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_19],]), (_coconut.typing.Tuple[_coconut_typevar_A_19,])]:  #290 (line in Coconut source)
    """
    data ReqBody' (mods :: [Type]) (contentTypes :: [Type]) (a :: Type)
    -- ReqBody_([Lenient], [JSON], User) is an Either, for a handler that wants
    --  to know about the ones that can't be parsed
    """  #295 (line in Coconut source)
    return ReqBodyOf(mods, ctypes, tp)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ReqBody_)  #290 (line in Coconut source)


class RemoteHost(_coconut.collections.namedtuple("RemoteHost", ()), Combinator[T.Tuple[SockAddr], T.Tuple[()]]):  #299 (line in Coconut source)
    """
    data RemoteHost
    -- gives the handler the address that the request is from
    """  #303 (line in Coconut source)
    __slots__ = ()  #299 (line in Coconut source)
    _coconut_is_data = True  #299 (line in Coconut source)
    __match_args__ = ()  #299 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #299 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #299 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #299 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #299 (line in Coconut source)
    def __eq__(self, other):  #299 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #299 (line in Coconut source)
    def __hash__(self):  #299 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #299 (line in Coconut source)
    if not TYPE_CHECKING:  #299 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #299 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #299 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #299 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #299 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #299 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #299 (line in Coconut source)
    clientArgs = 0  #304 (line in Coconut source)


class IsSecure(_coconut.collections.namedtuple("IsSecure", ()), Combinator[T.Tuple[bool], T.Tuple[()]]):  #307 (line in Coconut source)
    """
    data IsSecure = Secure | NotSecure
    -- gives the handler whether the request came over HTTPS
    """  #311 (line in Coconut source)
    __slots__ = ()  #307 (line in Coconut source)
    _coconut_is_data = True  #307 (line in Coconut source)
    __match_args__ = ()  #307 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #307 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #307 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #307 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #307 (line in Coconut source)
    def __eq__(self, other):  #307 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #307 (line in Coconut source)
    def __hash__(self):  #307 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #307 (line in Coconut source)
    if not TYPE_CHECKING:  #307 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #307 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #307 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #307 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #307 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #307 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #307 (line in Coconut source)
    clientArgs = 0  #312 (line in Coconut source)


class HttpVersion(_coconut.collections.namedtuple("HttpVersion", ()), Combinator[T.Tuple[_HttpVersion], T.Tuple[()]]):  #315 (line in Coconut source)
    """
    data HttpVersion = HttpVersion {httpMajor :: Int, httpMinor :: Int}
    -- gives the handler the request's version of HTTP
    """  #319 (line in Coconut source)
    __slots__ = ()  #315 (line in Coconut source)
    _coconut_is_data = True  #315 (line in Coconut source)
    __match_args__ = ()  #315 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #315 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #315 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #315 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #315 (line in Coconut source)
    def __eq__(self, other):  #315 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #315 (line in Coconut source)
    def __hash__(self):  #315 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #315 (line in Coconut source)
    if not TYPE_CHECKING:  #315 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #315 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #315 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #315 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #315 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #315 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #315 (line in Coconut source)
    clientArgs = 0  #320 (line in Coconut source)


class Vault(_coconut.collections.namedtuple("Vault", ()), Combinator[T.Tuple[_Vault.Vault], T.Tuple[()]]):  #323 (line in Coconut source)
    """
    type Vault = Vault RealWorld
    -- gives the handler what middleware has put in the request's vault
    """  #327 (line in Coconut source)
    __slots__ = ()  #323 (line in Coconut source)
    _coconut_is_data = True  #323 (line in Coconut source)
    __match_args__ = ()  #323 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #323 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #323 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #323 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #323 (line in Coconut source)
    def __eq__(self, other):  #323 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #323 (line in Coconut source)
    def __hash__(self):  #323 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #323 (line in Coconut source)
    if not TYPE_CHECKING:  #323 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #323 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #323 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #323 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #323 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #323 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #323 (line in Coconut source)
    clientArgs = 0  #328 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #331 (line in Coconut source)
if TYPE_CHECKING:  #331 (line in Coconut source)
    class _coconut_data_fields_WithResource(_coconut.typing.Tuple['T.Type[_coconut_typevar_A_20]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_20]):  #331 (line in Coconut source)
        __match_args__ = ('resourceType',)  #331 (line in Coconut source)
        def __new__(cls, resourceType: 'T.Type[_coconut_typevar_A_20]'):  #331 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #331 (line in Coconut source)
        @_coconut.property  #331 (line in Coconut source)
        def resourceType(self) -> 'T.Type[_coconut_typevar_A_20]':  #331 (line in Coconut source)
            raise _coconut.NotImplementedError()  #331 (line in Coconut source)
else:  #331 (line in Coconut source)
    class _coconut_data_fields_WithResource(_coconut.typing.NamedTuple("WithResource", [("resourceType", 'T.Type[_coconut_typevar_A_20]')]), _coconut.typing.Generic[_coconut_typevar_A_20]):  #331 (line in Coconut source)
        __slots__ = ()  #331 (line in Coconut source)
class WithResource(_coconut_data_fields_WithResource[_coconut_typevar_A_20], Combinator[T.Tuple[_coconut_typevar_A_20], T.Tuple[()]], _coconut.typing.Generic[_coconut_typevar_A_20]):  #331 (line in Coconut source)
    """
    data WithResource res
    -- gives the handler something from the Acquire in the context (see
    --  Resource, in Servant.Server), which is freed once it's done
    """  #336 (line in Coconut source)
    __slots__ = ()  #331 (line in Coconut source)
    _coconut_is_data = True  #331 (line in Coconut source)
    __match_args__ = ('resourceType',)  #331 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #331 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #331 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #331 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #331 (line in Coconut source)
    def __eq__(self, other):  #331 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #331 (line in Coconut source)
    def __hash__(self):  #331 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #331 (line in Coconut source)
    if not TYPE_CHECKING:  #331 (line in Coconut source)
        resourceType: T.Type[_coconut_typevar_A_20]  #331 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #331 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #331 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #331 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #331 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #331 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resourceType,) = _coconut.data_field_getters(1)  #331 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #331 (line in Coconut source)
    clientArgs = 0  #337 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resourceType',))  #337 (line in Coconut source)

class Summary(_coconut.typing.NamedTuple("Summary", [("description", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #340 (line in Coconut source)
    """
    data Summary (sym :: Symbol)
    -- a few words on what a route is for
    """  #344 (line in Coconut source)
    __slots__ = ()  #340 (line in Coconut source)
    _coconut_is_data = True  #340 (line in Coconut source)
    __match_args__ = ('description',)  #340 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #340 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #340 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #340 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #340 (line in Coconut source)
    def __eq__(self, other):  #340 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #340 (line in Coconut source)
    def __hash__(self):  #340 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #340 (line in Coconut source)
    if not TYPE_CHECKING:  #340 (line in Coconut source)
        description: str  #340 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #340 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #340 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #340 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #340 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #340 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (description,) = _coconut.data_field_getters(1)  #340 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #340 (line in Coconut source)
    serverArgs = 0  #345 (line in Coconut source)
    clientArgs = 0  #346 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('description',))  #346 (line in Coconut source)

class Description(_coconut.typing.NamedTuple("Description", [("description", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #349 (line in Coconut source)
    """
    data Description (sym :: Symbol)
    -- more words on what a route is for
    """  #353 (line in Coconut source)
    __slots__ = ()  #349 (line in Coconut source)
    _coconut_is_data = True  #349 (line in Coconut source)
    __match_args__ = ('description',)  #349 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #349 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #349 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #349 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #349 (line in Coconut source)
    def __eq__(self, other):  #349 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #349 (line in Coconut source)
    def __hash__(self):  #349 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #349 (line in Coconut source)
    if not TYPE_CHECKING:  #349 (line in Coconut source)
        description: str  #349 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #349 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #349 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #349 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #349 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #349 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (description,) = _coconut.data_field_getters(1)  #349 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #349 (line in Coconut source)
    serverArgs = 0  #354 (line in Coconut source)
    clientArgs = 0  #355 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('description',))  #355 (line in Coconut source)

_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #358 (line in Coconut source)
if TYPE_CHECKING:  #358 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.typing.Tuple['T.Type[_coconut_typevar_A_21]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_21]):  #358 (line in Coconut source)
        __match_args__ = ('fragmentType',)  #358 (line in Coconut source)
        def __new__(cls, fragmentType: 'T.Type[_coconut_typevar_A_21]'):  #358 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #358 (line in Coconut source)
        @_coconut.property  #358 (line in Coconut source)
        def fragmentType(self) -> 'T.Type[_coconut_typevar_A_21]':  #358 (line in Coconut source)
            raise _coconut.NotImplementedError()  #358 (line in Coconut source)
else:  #358 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.typing.NamedTuple("Fragment", [("fragmentType", 'T.Type[_coconut_typevar_A_21]')]), _coconut.typing.Generic[_coconut_typevar_A_21]):  #358 (line in Coconut source)
        __slots__ = ()  #358 (line in Coconut source)
class Fragment(_coconut_data_fields_Fragment[_coconut_typevar_A_21], Combinator[T.Tuple[()], T.Tuple[()]], _coconut.typing.Generic[_coconut_typevar_A_21]):  #358 (line in Coconut source)
    """
    data Fragment (a :: Type)
    -- what comes after the # in a link. (Browsers don't send it, so it's only
    --  an argument in Servant.Links.)
    """  #363 (line in Coconut source)
    __slots__ = ()  #358 (line in Coconut source)
    _coconut_is_data = True  #358 (line in Coconut source)
    __match_args__ = ('fragmentType',)  #358 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #358 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #358 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #358 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #358 (line in Coconut source)
    def __eq__(self, other):  #358 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #358 (line in Coconut source)
    def __hash__(self):  #358 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #358 (line in Coconut source)
    if not TYPE_CHECKING:  #358 (line in Coconut source)
        fragmentType: T.Type[_coconut_typevar_A_21]  #358 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #358 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #358 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #358 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #358 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #358 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fragmentType,) = _coconut.data_field_getters(1)  #358 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #358 (line in Coconut source)
    serverArgs = 0  #364 (line in Coconut source)
    clientArgs = 0  #365 (line in Coconut source)
    linkArgs = 1  #366 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fragmentType',))  #366 (line in Coconut source)

class WithNamedContext(_coconut.typing.NamedTuple("WithNamedContext", [("contextName", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #369 (line in Coconut source)
    """
    data WithNamedContext (name :: Symbol) (subContext :: [Type]) subApi
    -- WithNamedContext("admin") / api uses what's in the context's
    --  NamedContext("admin", ...) for the API
    """  #374 (line in Coconut source)
    __slots__ = ()  #369 (line in Coconut source)
    _coconut_is_data = True  #369 (line in Coconut source)
    __match_args__ = ('contextName',)  #369 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #369 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #369 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #369 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #369 (line in Coconut source)
    def __eq__(self, other):  #369 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #369 (line in Coconut source)
    def __hash__(self):  #369 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #369 (line in Coconut source)
    if not TYPE_CHECKING:  #369 (line in Coconut source)
        contextName: str  #369 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #369 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #369 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #369 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #369 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #369 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contextName,) = _coconut.data_field_getters(1)  #369 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #369 (line in Coconut source)
    serverArgs = 0  #375 (line in Coconut source)
    clientArgs = 0  #376 (line in Coconut source)


# Authentication:


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contextName',))  #376 (line in Coconut source)

class BasicAuthData(_coconut.typing.NamedTuple("BasicAuthData", [("basicAuthUsername", 'bytes'), ("basicAuthPassword", 'bytes')])):  #382 (line in Coconut source)
    """
    data BasicAuthData = BasicAuthData {basicAuthUsername :: ByteString, basicAuthPassword :: ByteString}
    """  #385 (line in Coconut source)

    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ('basicAuthUsername', 'basicAuthPassword')  #382 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #382 (line in Coconut source)
    def __eq__(self, other):  #382 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #382 (line in Coconut source)
    def __hash__(self):  #382 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        basicAuthUsername: bytes  #382 (line in Coconut source)
        basicAuthPassword: bytes  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (basicAuthUsername, basicAuthPassword,) = _coconut.data_field_getters(2)  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)

    def __repr__(self) -> str:  #387 (line in Coconut source)
        return f"BasicAuthData({self.basicAuthUsername!r}, <REDACTED>)"  #387 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('basicAuthUsername', 'basicAuthPassword'))  #387 (line in Coconut source)

_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #390 (line in Coconut source)
if TYPE_CHECKING:  #390 (line in Coconut source)
    class _coconut_data_fields_BasicAuth(_coconut.typing.Tuple['str', 'T.Type[_coconut_typevar_A_22]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_22]):  #390 (line in Coconut source)
        __match_args__ = ('realm', 'userType')  #390 (line in Coconut source)
        def __new__(cls, realm: 'str', userType: 'T.Type[_coconut_typevar_A_22]'):  #390 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #390 (line in Coconut source)
        @_coconut.property  #390 (line in Coconut source)
        def realm(self) -> 'str':  #390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #390 (line in Coconut source)
        @_coconut.property  #390 (line in Coconut source)
        def userType(self) -> 'T.Type[_coconut_typevar_A_22]':  #390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #390 (line in Coconut source)
else:  #390 (line in Coconut source)
    class _coconut_data_fields_BasicAuth(_coconut.typing.NamedTuple("BasicAuth", [("realm", 'str'), ("userType", 'T.Type[_coconut_typevar_A_22]')]), _coconut.typing.Generic[_coconut_typevar_A_22]):  #390 (line in Coconut source)
        __slots__ = ()  #390 (line in Coconut source)
class BasicAuth(_coconut_data_fields_BasicAuth[_coconut_typevar_A_22], Combinator[T.Tuple[_coconut_typevar_A_22], T.Tuple[BasicAuthData]], _coconut.typing.Generic[_coconut_typevar_A_22]):  #390 (line in Coconut source)
    """
    data BasicAuth (realm :: Symbol) (userData :: Type)
    -- a name and password, that a BasicAuthCheck in the context turns into a
    --  user. A client has a BasicAuthData as its argument.
    """  #395 (line in Coconut source)


    __slots__ = ()  #390 (line in Coconut source)
    _coconut_is_data = True  #390 (line in Coconut source)
    __match_args__ = ('realm', 'userType')  #390 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #390 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #390 (line in Coconut source)
    def __eq__(self, other):  #390 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #390 (line in Coconut source)
    def __hash__(self):  #390 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #390 (line in Coconut source)
    if not TYPE_CHECKING:  #390 (line in Coconut source)
        realm: str  #390 (line in Coconut source)
        userType: T.Type[_coconut_typevar_A_22]  #390 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #390 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #390 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #390 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #390 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #390 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (realm, userType,) = _coconut.data_field_getters(2)  #390 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #390 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('realm', 'userType'))  #390 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #398 (line in Coconut source)
if TYPE_CHECKING:  #398 (line in Coconut source)
    class _coconut_data_fields_AuthenticatedRequest(_coconut.typing.Tuple['_coconut_typevar_A_23', '_coconut.typing.Callable[[_coconut_typevar_A_23, T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #398 (line in Coconut source)
        __match_args__ = ('authClientData', 'authenticate')  #398 (line in Coconut source)
        def __new__(cls, authClientData: '_coconut_typevar_A_23', authenticate: '_coconut.typing.Callable[[_coconut_typevar_A_23, T.Any], T.Any]'):  #398 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #398 (line in Coconut source)
        @_coconut.property  #398 (line in Coconut source)
        def authClientData(self) -> '_coconut_typevar_A_23':  #398 (line in Coconut source)
            raise _coconut.NotImplementedError()  #398 (line in Coconut source)
        @_coconut.property  #398 (line in Coconut source)
        def authenticate(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_23, T.Any], T.Any]':  #398 (line in Coconut source)
            raise _coconut.NotImplementedError()  #398 (line in Coconut source)
else:  #398 (line in Coconut source)
    class _coconut_data_fields_AuthenticatedRequest(_coconut.typing.NamedTuple("AuthenticatedRequest", [("authClientData", '_coconut_typevar_A_23'), ("authenticate", '_coconut.typing.Callable[[_coconut_typevar_A_23, T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #398 (line in Coconut source)
        __slots__ = ()  #398 (line in Coconut source)
class AuthenticatedRequest(_coconut_data_fields_AuthenticatedRequest[_coconut_typevar_A_23], _coconut.typing.Generic[_coconut_typevar_A_23]):  #398 (line in Coconut source)
    """
    newtype AuthenticatedRequest a = AuthenticatedRequest {unAuthReq :: (AuthClientData a, AuthClientData a -> Request -> Request)}
    -- see mkAuthenticatedRequest
    """  #402 (line in Coconut source)


    __slots__ = ()  #398 (line in Coconut source)
    _coconut_is_data = True  #398 (line in Coconut source)
    __match_args__ = ('authClientData', 'authenticate')  #398 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #398 (line in Coconut source)
    def __eq__(self, other):  #398 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #398 (line in Coconut source)
    def __hash__(self):  #398 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #398 (line in Coconut source)
    if not TYPE_CHECKING:  #398 (line in Coconut source)
        authClientData: _coconut_typevar_A_23  #398 (line in Coconut source)
        authenticate: _coconut.typing.Callable[[_coconut_typevar_A_23, T.Any], T.Any]  #398 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #398 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #398 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #398 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #398 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #398 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authClientData, authenticate,) = _coconut.data_field_getters(2)  #398 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #398 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authClientData', 'authenticate'))  #398 (line in Coconut source)

_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #405 (line in Coconut source)
if TYPE_CHECKING:  #405 (line in Coconut source)
    class _coconut_data_fields_AuthProtect(_coconut.typing.Tuple['str', 'T.Type[_coconut_typevar_A_24]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_24]):  #405 (line in Coconut source)
        __match_args__ = ('tag', 'userType')  #405 (line in Coconut source)
        def __new__(cls, tag: 'str', userType: 'T.Type[_coconut_typevar_A_24]'):  #405 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #405 (line in Coconut source)
        @_coconut.property  #405 (line in Coconut source)
        def tag(self) -> 'str':  #405 (line in Coconut source)
            raise _coconut.NotImplementedError()  #405 (line in Coconut source)
        @_coconut.property  #405 (line in Coconut source)
        def userType(self) -> 'T.Type[_coconut_typevar_A_24]':  #405 (line in Coconut source)
            raise _coconut.NotImplementedError()  #405 (line in Coconut source)
else:  #405 (line in Coconut source)
    class _coconut_data_fields_AuthProtect(_coconut.typing.NamedTuple("AuthProtect", [("tag", 'str'), ("userType", 'T.Type[_coconut_typevar_A_24]')]), _coconut.typing.Generic[_coconut_typevar_A_24]):  #405 (line in Coconut source)
        __slots__ = ()  #405 (line in Coconut source)
class AuthProtect(_coconut_data_fields_AuthProtect[_coconut_typevar_A_24], Combinator[T.Tuple[_coconut_typevar_A_24], T.Tuple[AuthenticatedRequest[T.Any]]], _coconut.typing.Generic[_coconut_typevar_A_24]):  #405 (line in Coconut source)
    """
    data AuthProtect (tag :: k)
    -- any other way to turn a request into a user, by an AuthHandler in the
    --  context. A client has an AuthenticatedRequest as its argument.
    """  #410 (line in Coconut source)


# Endpoints:


    __slots__ = ()  #405 (line in Coconut source)
    _coconut_is_data = True  #405 (line in Coconut source)
    __match_args__ = ('tag', 'userType')  #405 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #405 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #405 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #405 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #405 (line in Coconut source)
    def __eq__(self, other):  #405 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #405 (line in Coconut source)
    def __hash__(self):  #405 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #405 (line in Coconut source)
    if not TYPE_CHECKING:  #405 (line in Coconut source)
        tag: str  #405 (line in Coconut source)
        userType: T.Type[_coconut_typevar_A_24]  #405 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #405 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #405 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #405 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #405 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #405 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, userType,) = _coconut.data_field_getters(2)  #405 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #405 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'userType'))  #405 (line in Coconut source)

_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #416 (line in Coconut source)
if TYPE_CHECKING:  #416 (line in Coconut source)
    class _coconut_data_fields_Verb(_coconut.typing.Tuple['StdMethod', 'int', 'ContentTypes', 'T.Type[_coconut_typevar_A_25]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_25]):  #416 (line in Coconut source)
        __match_args__ = ('method', 'status', 'contentTypes', 'result')  #416 (line in Coconut source)
        def __new__(cls, method: 'StdMethod', status: 'int', contentTypes: 'ContentTypes', result: 'T.Type[_coconut_typevar_A_25]'):  #416 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #416 (line in Coconut source)
        @_coconut.property  #416 (line in Coconut source)
        def method(self) -> 'StdMethod':  #416 (line in Coconut source)
            raise _coconut.NotImplementedError()  #416 (line in Coconut source)
        @_coconut.property  #416 (line in Coconut source)
        def status(self) -> 'int':  #416 (line in Coconut source)
            raise _coconut.NotImplementedError()  #416 (line in Coconut source)
        @_coconut.property  #416 (line in Coconut source)
        def contentTypes(self) -> 'ContentTypes':  #416 (line in Coconut source)
            raise _coconut.NotImplementedError()  #416 (line in Coconut source)
        @_coconut.property  #416 (line in Coconut source)
        def result(self) -> 'T.Type[_coconut_typevar_A_25]':  #416 (line in Coconut source)
            raise _coconut.NotImplementedError()  #416 (line in Coconut source)
else:  #416 (line in Coconut source)
    class _coconut_data_fields_Verb(_coconut.typing.NamedTuple("Verb", [("method", 'StdMethod'), ("status", 'int'), ("contentTypes", 'ContentTypes'), ("result", 'T.Type[_coconut_typevar_A_25]')]), _coconut.typing.Generic[_coconut_typevar_A_25]):  #416 (line in Coconut source)
        __slots__ = ()  #416 (line in Coconut source)
class Verb(_coconut_data_fields_Verb[_coconut_typevar_A_25], Endpoint[_coconut_typevar_A_25], _coconut.typing.Generic[_coconut_typevar_A_25]):  #416 (line in Coconut source)
    """
    data Verb (method :: k1) (statusCode :: Nat) (contentTypes :: [Type]) (a :: Type)
    -- Get([JSON], User) is Verb(GET(), 200, [JSON], User)
    """  #420 (line in Coconut source)


    __slots__ = ()  #416 (line in Coconut source)
    _coconut_is_data = True  #416 (line in Coconut source)
    __match_args__ = ('method', 'status', 'contentTypes', 'result')  #416 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #416 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #416 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #416 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #416 (line in Coconut source)
    def __eq__(self, other):  #416 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #416 (line in Coconut source)
    def __hash__(self):  #416 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #416 (line in Coconut source)
    if not TYPE_CHECKING:  #416 (line in Coconut source)
        method: StdMethod  #416 (line in Coconut source)
        status: int  #416 (line in Coconut source)
        contentTypes: ContentTypes  #416 (line in Coconut source)
        result: T.Type[_coconut_typevar_A_25]  #416 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #416 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #416 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #416 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #416 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #416 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status, contentTypes, result,) = _coconut.data_field_getters(4)  #416 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #416 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status', 'contentTypes', 'result'))  #416 (line in Coconut source)

_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #429 (line in Coconut source)
class VerbOf(_coconut.typing.NamedTuple("VerbOf", [("method", 'StdMethod'), ("status", 'int')])):  #423 (line in Coconut source)
    """
    What makes a Verb with this method and status: Get([JSON], User). The type
    can be WithHeaders([...], User), and NoContent if there isn't anything.
    """  #427 (line in Coconut source)

    __slots__ = ()  #423 (line in Coconut source)
    _coconut_is_data = True  #423 (line in Coconut source)
    __match_args__ = ('method', 'status')  #423 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #423 (line in Coconut source)
    def __eq__(self, other):  #423 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #423 (line in Coconut source)
    def __hash__(self):  #423 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #423 (line in Coconut source)
    if not TYPE_CHECKING:  #423 (line in Coconut source)
        method: StdMethod  #423 (line in Coconut source)
        status: int  #423 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #423 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #423 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #423 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #423 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #423 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status,) = _coconut.data_field_getters(2)  #423 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #423 (line in Coconut source)

    if TYPE_CHECKING:  #429 (line in Coconut source)
        @_coconut.typing.overload  #429 (line in Coconut source)
        def __call__(self, contentTypes: ContentTypes, result: T.Type[_coconut_typevar_A_26]) -> Verb[_coconut_typevar_A_26]:  #429 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #429 (line in Coconut source)
        @_coconut.typing.overload  #429 (line in Coconut source)
        def __call__(self, contentTypes: ContentTypes, result: T.Any) -> Verb[T.Any]:  #429 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #429 (line in Coconut source)
        def __call__(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #429 (line in Coconut source)
    else:  #429 (line in Coconut source)
        @_coconut_match_params('0 self, contentTypes, result')  #429 (line in Coconut source)
        def __call__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #429 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #429 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #429 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
            if not _coconut_match_check_2:  #433 (line in Coconut source)
                if TYPE_CHECKING:  #433 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #433 (line in Coconut source)
                    _coconut_match_set_name_contentTypes = _coconut_sentinel  #433 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #433 (line in Coconut source)
                    self = _coconut_sentinel  #433 (line in Coconut source)
                    contentTypes = _coconut_sentinel  #433 (line in Coconut source)
                    result = _coconut_sentinel  #433 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("contentTypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("result" in _coconut_match_kwargs)):  #433 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #433 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("contentTypes")  #433 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("result")  #433 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_6  #433 (line in Coconut source)
                    _coconut_match_set_name_contentTypes = _coconut_match_temp_7  #433 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_8  #433 (line in Coconut source)
                    if not _coconut_match_kwargs:  #433 (line in Coconut source)
                        _coconut_match_check_2 = True  #433 (line in Coconut source)
                if _coconut_match_check_2:  #433 (line in Coconut source)
                    self = _coconut_match_set_name_self  #433 (line in Coconut source)
                    contentTypes = _coconut_match_set_name_contentTypes  #433 (line in Coconut source)
                    result = _coconut_match_set_name_result  #433 (line in Coconut source)

                    return Verb(self.method, self.status, contentTypes, result)  #433 (line in Coconut source)


#: type Get = Verb 'GET 200

            if _coconut_match_check_2 is False:  #429 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __call__[A]:', _coconut_match_args)  #429 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status'))  #433 (line in Coconut source)

Get = VerbOf(GET(), 200)  #437 (line in Coconut source)
#: type Post = Verb 'POST 200
Post = VerbOf(POST(), 200)  #439 (line in Coconut source)
#: type Put = Verb 'PUT 200
Put = VerbOf(PUT(), 200)  #441 (line in Coconut source)
#: type Delete = Verb 'DELETE 200
Delete = VerbOf(DELETE(), 200)  #443 (line in Coconut source)
#: type Patch = Verb 'PATCH 200
Patch = VerbOf(PATCH(), 200)  #445 (line in Coconut source)
#: type PostCreated = Verb 'POST 201
PostCreated = VerbOf(POST(), 201)  #447 (line in Coconut source)
#: type PutCreated = Verb 'PUT 201
PutCreated = VerbOf(PUT(), 201)  #449 (line in Coconut source)
#: type GetAccepted = Verb 'GET 202
GetAccepted = VerbOf(GET(), 202)  #451 (line in Coconut source)
#: type PostAccepted = Verb 'POST 202
PostAccepted = VerbOf(POST(), 202)  #453 (line in Coconut source)
#: type DeleteAccepted = Verb 'DELETE 202
DeleteAccepted = VerbOf(DELETE(), 202)  #455 (line in Coconut source)
#: type PatchAccepted = Verb 'PATCH 202
PatchAccepted = VerbOf(PATCH(), 202)  #457 (line in Coconut source)
#: type PutAccepted = Verb 'PUT 202
PutAccepted = VerbOf(PUT(), 202)  #459 (line in Coconut source)
#: type GetNonAuthoritative = Verb 'GET 203
GetNonAuthoritative = VerbOf(GET(), 203)  #461 (line in Coconut source)
#: type PostNonAuthoritative = Verb 'POST 203
PostNonAuthoritative = VerbOf(POST(), 203)  #463 (line in Coconut source)
#: type DeleteNonAuthoritative = Verb 'DELETE 203
DeleteNonAuthoritative = VerbOf(DELETE(), 203)  #465 (line in Coconut source)
#: type PatchNonAuthoritative = Verb 'PATCH 203
PatchNonAuthoritative = VerbOf(PATCH(), 203)  #467 (line in Coconut source)
#: type PutNonAuthoritative = Verb 'PUT 203
PutNonAuthoritative = VerbOf(PUT(), 203)  #469 (line in Coconut source)
#: type GetResetContent = Verb 'GET 205
GetResetContent = VerbOf(GET(), 205)  #471 (line in Coconut source)
#: type PostResetContent = Verb 'POST 205
PostResetContent = VerbOf(POST(), 205)  #473 (line in Coconut source)
#: type GetPartialContent = Verb 'GET 206
GetPartialContent = VerbOf(GET(), 206)  #475 (line in Coconut source)


class NoContentVerb(_coconut.typing.NamedTuple("NoContentVerb", [("method", 'StdMethod')]), Endpoint[NoContent]):  #478 (line in Coconut source)
    """
    data NoContentVerb (method :: k1)
    -- a status of 204, and no body, whatever the request accepts
    """  #482 (line in Coconut source)


#: type GetNoContent = NoContentVerb 'GET
    __slots__ = ()  #478 (line in Coconut source)
    _coconut_is_data = True  #478 (line in Coconut source)
    __match_args__ = ('method',)  #478 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #478 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #478 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #478 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #478 (line in Coconut source)
    def __eq__(self, other):  #478 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #478 (line in Coconut source)
    def __hash__(self):  #478 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #478 (line in Coconut source)
    if not TYPE_CHECKING:  #478 (line in Coconut source)
        method: StdMethod  #478 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #478 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #478 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #478 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #478 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #478 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method,) = _coconut.data_field_getters(1)  #478 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #478 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method',))  #478 (line in Coconut source)

GetNoContent = NoContentVerb(GET())  #486 (line in Coconut source)
#: type PostNoContent = NoContentVerb 'POST
PostNoContent = NoContentVerb(POST())  #488 (line in Coconut source)
#: type DeleteNoContent = NoContentVerb 'DELETE
DeleteNoContent = NoContentVerb(DELETE())  #490 (line in Coconut source)
#: type PatchNoContent = NoContentVerb 'PATCH
PatchNoContent = NoContentVerb(PATCH())  #492 (line in Coconut source)
#: type PutNoContent = NoContentVerb 'PUT
PutNoContent = NoContentVerb(PUT())  #494 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #497 (line in Coconut source)
if TYPE_CHECKING:  #497 (line in Coconut source)
    class _coconut_data_fields_WithStatus(_coconut.typing.Tuple['int', '_coconut_typevar_A_27'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_27]):  #497 (line in Coconut source)
        __match_args__ = ('status', 'result')  #497 (line in Coconut source)
        def __new__(cls, status: 'int', result: '_coconut_typevar_A_27'):  #497 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #497 (line in Coconut source)
        @_coconut.property  #497 (line in Coconut source)
        def status(self) -> 'int':  #497 (line in Coconut source)
            raise _coconut.NotImplementedError()  #497 (line in Coconut source)
        @_coconut.property  #497 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_27':  #497 (line in Coconut source)
            raise _coconut.NotImplementedError()  #497 (line in Coconut source)
else:  #497 (line in Coconut source)
    class _coconut_data_fields_WithStatus(_coconut.typing.NamedTuple("WithStatus", [("status", 'int'), ("result", '_coconut_typevar_A_27')]), _coconut.typing.Generic[_coconut_typevar_A_27]):  #497 (line in Coconut source)
        __slots__ = ()  #497 (line in Coconut source)
class WithStatus(_coconut_data_fields_WithStatus[_coconut_typevar_A_27], _coconut.typing.Generic[_coconut_typevar_A_27]):  #497 (line in Coconut source)
    """
    newtype WithStatus (k :: Nat) a = WithStatus a
    -- a UVerb's result: one of its statuses, and a value of that one's type
    """  #501 (line in Coconut source)


    __slots__ = ()  #497 (line in Coconut source)
    _coconut_is_data = True  #497 (line in Coconut source)
    __match_args__ = ('status', 'result')  #497 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #497 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #497 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #497 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #497 (line in Coconut source)
    def __eq__(self, other):  #497 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #497 (line in Coconut source)
    def __hash__(self):  #497 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #497 (line in Coconut source)
    if not TYPE_CHECKING:  #497 (line in Coconut source)
        status: int  #497 (line in Coconut source)
        result: _coconut_typevar_A_27  #497 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #497 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #497 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #497 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #497 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #497 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, result,) = _coconut.data_field_getters(2)  #497 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #497 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'result'))  #497 (line in Coconut source)

class UVerb(_coconut.typing.NamedTuple("UVerb", [("method", 'StdMethod'), ("contentTypes", 'ContentTypes'), ("results", 'T.Mapping[int, T.Any]')]),  #504 (line in Coconut source)
    Endpoint[WithStatus[T.Any]]):  #506 (line in Coconut source)
    """
    data UVerb (method :: StdMethod) (contentTypes :: [Type]) (as :: [Type])
    -- results of several types, one for each status:
    --  UVerb(GET(), [JSON], {200: User, 303: WithHeaders([...], NoContent), 404: str}),
    --  whose handler ends with WithStatus(200, user)
    """  #512 (line in Coconut source)


    __slots__ = ()  #504 (line in Coconut source)
    _coconut_is_data = True  #504 (line in Coconut source)
    __match_args__ = ('method', 'contentTypes', 'results')  #504 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #504 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #504 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #504 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #504 (line in Coconut source)
    def __eq__(self, other):  #504 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #504 (line in Coconut source)
    def __hash__(self):  #504 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #504 (line in Coconut source)
    if not TYPE_CHECKING:  #504 (line in Coconut source)
        method: StdMethod  #504 (line in Coconut source)
        contentTypes: ContentTypes  #504 (line in Coconut source)
        results: T.Mapping[int, T.Any]  #504 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #504 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #504 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #504 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #504 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #504 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, contentTypes, results,) = _coconut.data_field_getters(3)  #504 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #504 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'contentTypes', 'results'))  #504 (line in Coconut source)

class Raw(_coconut.collections.namedtuple("Raw", ()), Api[Application, T.Callable[[T.Any,], ClientM[Response[bytes]]]]):  #515 (line in Coconut source)
    """
    data Raw
    -- any application of Network.Wai. The path that it's given is what's left
    --  of it. A client has the method as an argument.
    """  #520 (line in Coconut source)


    __slots__ = ()  #515 (line in Coconut source)
    _coconut_is_data = True  #515 (line in Coconut source)
    __match_args__ = ()  #515 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #515 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #515 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #515 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #515 (line in Coconut source)
    def __eq__(self, other):  #515 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #515 (line in Coconut source)
    def __hash__(self):  #515 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #515 (line in Coconut source)
    if not TYPE_CHECKING:  #515 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #515 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #515 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #515 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #515 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #515 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #515 (line in Coconut source)

class EmptyAPI(_coconut.collections.namedtuple("EmptyAPI", ()), Api[T.Any, T.Any]):  #523 (line in Coconut source)
    """
    data EmptyAPI = EmptyAPI
    -- an API that there isn't anything in
    """  #527 (line in Coconut source)


    __slots__ = ()  #523 (line in Coconut source)
    _coconut_is_data = True  #523 (line in Coconut source)
    __match_args__ = ()  #523 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #523 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #523 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #523 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #523 (line in Coconut source)
    def __eq__(self, other):  #523 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #523 (line in Coconut source)
    def __hash__(self):  #523 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #523 (line in Coconut source)
    if not TYPE_CHECKING:  #523 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #523 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #523 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #523 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #523 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #523 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #523 (line in Coconut source)

class NamedRoutes(_coconut.typing.NamedTuple("NamedRoutes", [("routes", 'T.Any')]), Api[T.Any, T.Any]):  #530 (line in Coconut source)
    """
    data NamedRoutes (api :: Type -> Type)
    -- the routes that are attributes of a class. Its server is anything that
    --  has the handlers as attributes, such as another class, and its client is
    --  an object that has the client functions:

        class Users:
            list = Get([JSON], Users)
            get = Capture("id", int) / Get([JSON], User)

        class handlers:
            def list() -> Handler[User[]] = ...
            def get(id: int) -> Handler[User] = ...

        serve("users" / NamedRoutes(Users), handlers)
        client("users" / NamedRoutes(Users)).get(3)
    """  #547 (line in Coconut source)

    __slots__ = ()  #530 (line in Coconut source)
    _coconut_is_data = True  #530 (line in Coconut source)
    __match_args__ = ('routes',)  #530 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #530 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #530 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #530 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #530 (line in Coconut source)
    def __eq__(self, other):  #530 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #530 (line in Coconut source)
    def __hash__(self):  #530 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #530 (line in Coconut source)
    if not TYPE_CHECKING:  #530 (line in Coconut source)
        routes: T.Any  #530 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #530 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #530 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #530 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #530 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #530 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (routes,) = _coconut.data_field_getters(1)  #530 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #530 (line in Coconut source)

    def named(self) -> T.Dict[str, Api[T.Any, T.Any]]:  #549 (line in Coconut source)
        """The routes, by name, in the order that they were written in."""  #550 (line in Coconut source)
        return {name: x for name, x in vars(self.routes).items() if (isinstance)(x, Api)}  #551 (line in Coconut source)


# Streams:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('routes',))  #551 (line in Coconut source)

_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #557 (line in Coconut source)
if TYPE_CHECKING:  #557 (line in Coconut source)
    class _coconut_data_fields_StreamOf(_coconut.typing.Tuple['StdMethod', 'int', 'T.Any', 'T.Type[Accept]', 'T.Type[_coconut_typevar_A_28]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_28]):  #557 (line in Coconut source)
        __match_args__ = ('method', 'status', 'framing', 'contentType', 'result')  #557 (line in Coconut source)
        def __new__(cls,  #557 (line in Coconut source)
            method: 'StdMethod', status: 'int', framing: 'T.Any', contentType: 'T.Type[Accept]', result: 'T.Type[_coconut_typevar_A_28]'):  #558 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #557 (line in Coconut source)
        @_coconut.property  #557 (line in Coconut source)
        def method(self) -> 'StdMethod':  #557 (line in Coconut source)
            raise _coconut.NotImplementedError()  #557 (line in Coconut source)
        @_coconut.property  #557 (line in Coconut source)
        def status(self) -> 'int':  #557 (line in Coconut source)
            raise _coconut.NotImplementedError()  #557 (line in Coconut source)
        @_coconut.property  #557 (line in Coconut source)
        def framing(self) -> 'T.Any':  #557 (line in Coconut source)
            raise _coconut.NotImplementedError()  #557 (line in Coconut source)
        @_coconut.property  #557 (line in Coconut source)
        def contentType(self) -> 'T.Type[Accept]':  #557 (line in Coconut source)
            raise _coconut.NotImplementedError()  #557 (line in Coconut source)
        @_coconut.property  #557 (line in Coconut source)
        def result(self) -> 'T.Type[_coconut_typevar_A_28]':  #557 (line in Coconut source)
            raise _coconut.NotImplementedError()  #557 (line in Coconut source)
else:  #557 (line in Coconut source)
    class _coconut_data_fields_StreamOf(_coconut.typing.NamedTuple("StreamOf", [("method", 'StdMethod'), ("status", 'int'), ("framing", 'T.Any'), ("contentType", 'T.Type[Accept]'), ("result", 'T.Type[_coconut_typevar_A_28]')]), _coconut.typing.Generic[_coconut_typevar_A_28]):  #557 (line in Coconut source)
        __slots__ = ()  #557 (line in Coconut source)
class StreamOf(_coconut_data_fields_StreamOf[_coconut_typevar_A_28],  #557 (line in Coconut source)
    Endpoint[ConduitT[T.Any, _coconut_typevar_A_28, T.Any]], _coconut.typing.Generic[_coconut_typevar_A_28]):  #559 (line in Coconut source)
    """
    data Stream (method :: k1) (status :: Nat) (framing :: Type) (contentType :: Type) (a :: Type)
    """  #562 (line in Coconut source)


    __slots__ = ()  #557 (line in Coconut source)
    _coconut_is_data = True  #557 (line in Coconut source)
    __match_args__ = ('method', 'status', 'framing', 'contentType', 'result')  #557 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #557 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #557 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #557 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #557 (line in Coconut source)
    def __eq__(self, other):  #557 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #557 (line in Coconut source)
    def __hash__(self):  #557 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #557 (line in Coconut source)
    if not TYPE_CHECKING:  #557 (line in Coconut source)
        method: StdMethod  #557 (line in Coconut source)
        status: int  #557 (line in Coconut source)
        framing: T.Any  #557 (line in Coconut source)
        contentType: T.Type[Accept]  #557 (line in Coconut source)
        result: T.Type[_coconut_typevar_A_28]  #557 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #557 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #557 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #557 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #557 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #557 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status, framing, contentType, result,) = _coconut.data_field_getters(5)  #557 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #557 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status', 'framing', 'contentType', 'result'))  #557 (line in Coconut source)

_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #565 (line in Coconut source)

def Stream(  #565 (line in Coconut source)
    method: StdMethod, status: int, framing: T.Any, contentType: T.Type[Accept], tp: T.Type[_coconut_typevar_A_29]  #566 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_29]:  #567 (line in Coconut source)
    """
    data Stream (method :: k1) (status :: Nat) (framing :: Type) (contentType :: Type) (a :: Type)
    -- values that are sent as they're made, by a conduit (or from any iterable):
    --  see Servant.API.Stream
    """  #572 (line in Coconut source)
    return StreamOf(method, status, framing, contentType, tp)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Stream)  #565 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #576 (line in Coconut source)

def StreamGet(framing: T.Any, contentType: T.Type[Accept], tp: T.Type[_coconut_typevar_A_30]) -> StreamOf[_coconut_typevar_A_30]:  #576 (line in Coconut source)
    """
    type StreamGet = Stream 'GET 200
    -- StreamGet(NewlineFraming, JSON, User)
    """  #580 (line in Coconut source)
    return StreamOf(GET(), 200, framing, contentType, tp)  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(StreamGet)  #576 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #584 (line in Coconut source)

def StreamPost(framing: T.Any, contentType: T.Type[Accept], tp: T.Type[_coconut_typevar_A_31]) -> StreamOf[_coconut_typevar_A_31]:  #584 (line in Coconut source)
    """
    type StreamPost = Stream 'POST 200
    """  #587 (line in Coconut source)
    return StreamOf(POST(), 200, framing, contentType, tp)  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(StreamPost)  #584 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #591 (line in Coconut source)
if TYPE_CHECKING:  #591 (line in Coconut source)
    class _coconut_data_fields_StreamBody(_coconut.typing.Tuple['T.Any', 'T.Type[Accept]', 'T.Type[_coconut_typevar_A_32]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_32]):  #591 (line in Coconut source)
        __match_args__ = ('framing', 'contentType', 'bodyType')  #591 (line in Coconut source)
        def __new__(cls, framing: 'T.Any', contentType: 'T.Type[Accept]', bodyType: 'T.Type[_coconut_typevar_A_32]'):  #591 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #591 (line in Coconut source)
        @_coconut.property  #591 (line in Coconut source)
        def framing(self) -> 'T.Any':  #591 (line in Coconut source)
            raise _coconut.NotImplementedError()  #591 (line in Coconut source)
        @_coconut.property  #591 (line in Coconut source)
        def contentType(self) -> 'T.Type[Accept]':  #591 (line in Coconut source)
            raise _coconut.NotImplementedError()  #591 (line in Coconut source)
        @_coconut.property  #591 (line in Coconut source)
        def bodyType(self) -> 'T.Type[_coconut_typevar_A_32]':  #591 (line in Coconut source)
            raise _coconut.NotImplementedError()  #591 (line in Coconut source)
else:  #591 (line in Coconut source)
    class _coconut_data_fields_StreamBody(_coconut.typing.NamedTuple("StreamBody", [("framing", 'T.Any'), ("contentType", 'T.Type[Accept]'), ("bodyType", 'T.Type[_coconut_typevar_A_32]')]), _coconut.typing.Generic[_coconut_typevar_A_32]):  #591 (line in Coconut source)
        __slots__ = ()  #591 (line in Coconut source)
class StreamBody(_coconut_data_fields_StreamBody[_coconut_typevar_A_32], Combinator[  #591 (line in Coconut source)
    T.Tuple[ConduitT[T.Any, _coconut_typevar_A_32, T.Any]], T.Tuple[ConduitT[T.Any, _coconut_typevar_A_32, T.Any]]], _coconut.typing.Generic[_coconut_typevar_A_32]):  #592 (line in Coconut source)
    """
    data StreamBody' (mods :: [Type]) (framing :: Type) (contentType :: Type) (a :: Type)
    -- a body that's read as it arrives, which is a conduit
    """  #597 (line in Coconut source)


# What there is in an API:


    __slots__ = ()  #591 (line in Coconut source)
    _coconut_is_data = True  #591 (line in Coconut source)
    __match_args__ = ('framing', 'contentType', 'bodyType')  #591 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #591 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #591 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #591 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #591 (line in Coconut source)
    def __eq__(self, other):  #591 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #591 (line in Coconut source)
    def __hash__(self):  #591 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #591 (line in Coconut source)
    if not TYPE_CHECKING:  #591 (line in Coconut source)
        framing: T.Any  #591 (line in Coconut source)
        contentType: T.Type[Accept]  #591 (line in Coconut source)
        bodyType: T.Type[_coconut_typevar_A_32]  #591 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #591 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #591 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #591 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #591 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #591 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (framing, contentType, bodyType,) = _coconut.data_field_getters(3)  #591 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #591 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('framing', 'contentType', 'bodyType'))  #591 (line in Coconut source)

class Route(_coconut.typing.NamedTuple("Route", [("parts", 'T.Tuple[T.Any, ...]'), ("endpoint", 'Api[T.Any, T.Any]'), ("handle", '_coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...]], T.Any]')])):  #603 (line in Coconut source)
    """
    One way through an API: what there is along it, what's at the end, and how
    to find what handles it in the API's server, given all of its arguments.
    """  #607 (line in Coconut source)


    __slots__ = ()  #603 (line in Coconut source)
    _coconut_is_data = True  #603 (line in Coconut source)
    __match_args__ = ('parts', 'endpoint', 'handle')  #603 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #603 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #603 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #603 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #603 (line in Coconut source)
    def __eq__(self, other):  #603 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #603 (line in Coconut source)
    def __hash__(self):  #603 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #603 (line in Coconut source)
    if not TYPE_CHECKING:  #603 (line in Coconut source)
        parts: T.Tuple[T.Any, ...]  #603 (line in Coconut source)
        endpoint: Api[T.Any, T.Any]  #603 (line in Coconut source)
        handle: _coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...]], T.Any]  #603 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #603 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #603 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #603 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #603 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #603 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts, endpoint, handle,) = _coconut.data_field_getters(3)  #603 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #603 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts', 'endpoint', 'handle'))  #603 (line in Coconut source)

def countArgs(parts: T.Tuple[T.Any, ...], kind: str) -> int:  #610 (line in Coconut source)
    """
    How many arguments some parts have, of a kind that's "serverArgs",
    "clientArgs", or "linkArgs".
    """  #614 (line in Coconut source)
    return sum((0 if (isinstance)(part, str) else getattr(part, kind) for part in parts))  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countArgs)  #610 (line in Coconut source)


@_coconut_tco  #618 (line in Coconut source)
def _through(route: Route, choose: _coconut.typing.Callable[[T.Any], T.Any]) -> Route:  #618 (line in Coconut source)
    """A route of one of an API's parts, whose server is chosen from the whole one."""  #619 (line in Coconut source)
    return _coconut_tail_call_of(route._replace)(handle=lambda server, args: route.handle(choose(server), args))  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #618 (line in Coconut source)


@_coconut_tco  #623 (line in Coconut source)
def _after_parts(parts: T.Tuple[T.Any, ...], n: int, route: Route) -> Route:  #623 (line in Coconut source)
    """A route that has n arguments before it, for some parts, which its server is a function of."""  #624 (line in Coconut source)
    return _coconut_tail_call_of(route._replace)(  #625 (line in Coconut source)
        parts=(*parts, *route.parts),  #626 (line in Coconut source)
        handle=lambda server, args: route.handle(server(*args[:n]) if n else server, args[n:]))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_parts)  #623 (line in Coconut source)


if TYPE_CHECKING:  #631 (line in Coconut source)
    def routesOf(api: Api[T.Any, T.Any]) -> T.List[Route]:  #631 (line in Coconut source)
        """
    routesOf :: API -> [Route]
    -- all of an API's routes, in order. Anything that works from an API can be
    --  made from these.
    """  #631 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #631 (line in Coconut source)
else:  #631 (line in Coconut source)
    @_coconut_match_params('0 api', {"api": 'Api[T.Any, T.Any]', "return": 'T.List[Route]'})  #631 (line in Coconut source)
    def routesOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #631 (line in Coconut source)
        """
    routesOf :: API -> [Route]
    -- all of an API's routes, in order. Anything that works from an API can be
    --  made from these.
    """  #631 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #631 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #631 (line in Coconut source)

        if TYPE_CHECKING:  #631 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #631 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #631 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #631 (line in Coconut source)
        if not _coconut_match_check_3:  #638 (line in Coconut source)
            if TYPE_CHECKING:  #638 (line in Coconut source)
                _coconut_match_set_name_apis = _coconut_sentinel  #638 (line in Coconut source)
                apis = _coconut_sentinel  #638 (line in Coconut source)
            if _coconut_match_args_len == 1:  #638 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #638 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Several):  #638 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Several, 'Several', 1)  #638 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #638 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_10[0]  #638 (line in Coconut source)
                        if not _coconut_match_kwargs:  #638 (line in Coconut source)
                            _coconut_match_check_3 = True  #638 (line in Coconut source)
            if _coconut_match_check_3:  #638 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #638 (line in Coconut source)

                return [_through(route, _coconut.operator.itemgetter((i))) for i, api in enumerate(apis) for route in routesOf(api)]  #638 (line in Coconut source)

        if not _coconut_match_check_3:  #639 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #639 (line in Coconut source)
            if TYPE_CHECKING:  #639 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #639 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_sentinel  #639 (line in Coconut source)
                api = _coconut_sentinel  #639 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)):  #639 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #639 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, NamedRoutes):  #639 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_11  #639 (line in Coconut source)
                    if not _coconut_match_kwargs:  #639 (line in Coconut source)
                        _coconut_match_check_3 = True  #639 (line in Coconut source)
            if _coconut_match_check_3:  #639 (line in Coconut source)
                api = _coconut_match_set_name_api  #639 (line in Coconut source)

                return [_through(route, _coconut_complex_partial(getattr, {1: name}, 2, ())) for name, inner in api.named().items() for route in routesOf(inner)]  #640 (line in Coconut source)

        if not _coconut_match_check_3:  #641 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #641 (line in Coconut source)
            if TYPE_CHECKING:  #641 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #641 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_sentinel  #641 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #641 (line in Coconut source)
                parts = _coconut_sentinel  #641 (line in Coconut source)
                end = _coconut_sentinel  #641 (line in Coconut source)
            if _coconut_match_args_len == 1:  #641 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #641 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Under):  #641 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Under, 'Under', 2)  #641 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #641 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_13[0]  #641 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_13[1], Endpoint):  #641 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_13[1]  #641 (line in Coconut source)
                            if not _coconut_match_kwargs:  #641 (line in Coconut source)
                                _coconut_match_check_3 = True  #641 (line in Coconut source)
            if _coconut_match_check_3:  #641 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #641 (line in Coconut source)
                end = _coconut_match_set_name_end  #641 (line in Coconut source)

                return [Route(parts, end, lambda server, args: server(*args)),]  #641 (line in Coconut source)

        if not _coconut_match_check_3:  #642 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #642 (line in Coconut source)
            if TYPE_CHECKING:  #642 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #642 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_sentinel  #642 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_sentinel  #642 (line in Coconut source)
                parts = _coconut_sentinel  #642 (line in Coconut source)
                api = _coconut_sentinel  #642 (line in Coconut source)
            if _coconut_match_args_len == 1:  #642 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #642 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Under):  #642 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Under, 'Under', 2)  #642 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #642 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_15[0]  #642 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_15[1]  #642 (line in Coconut source)
                        if not _coconut_match_kwargs:  #642 (line in Coconut source)
                            _coconut_match_check_3 = True  #642 (line in Coconut source)
            if _coconut_match_check_3:  #642 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #642 (line in Coconut source)
                api = _coconut_match_set_name_api  #642 (line in Coconut source)

                return [_after_parts(parts, countArgs(parts, "serverArgs"), route) for route in routesOf(api)]  #642 (line in Coconut source)

        if not _coconut_match_check_3:  #643 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #643 (line in Coconut source)
            if TYPE_CHECKING:  #643 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #643 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #643 (line in Coconut source)
                end = _coconut_sentinel  #643 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #643 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #643 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, Endpoint):  #643 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_16  #643 (line in Coconut source)
                    if not _coconut_match_kwargs:  #643 (line in Coconut source)
                        _coconut_match_check_3 = True  #643 (line in Coconut source)
            if _coconut_match_check_3:  #643 (line in Coconut source)
                end = _coconut_match_set_name_end  #643 (line in Coconut source)

                return [Route((), end, lambda server, _: server()),]  #643 (line in Coconut source)

        if not _coconut_match_check_3:  #644 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #644 (line in Coconut source)
            if TYPE_CHECKING:  #644 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #644 (line in Coconut source)
            if _coconut_match_args_len == 1:  #644 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #644 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, EmptyAPI):  #644 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, EmptyAPI, 'EmptyAPI', 0)  #644 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #644 (line in Coconut source)
                        if not _coconut_match_kwargs:  #644 (line in Coconut source)
                            _coconut_match_check_3 = True  #644 (line in Coconut source)
            if _coconut_match_check_3:  #644 (line in Coconut source)

                return []  #644 (line in Coconut source)

        if not _coconut_match_check_3:  #645 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #645 (line in Coconut source)
            if TYPE_CHECKING:  #645 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #645 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #645 (line in Coconut source)
                end = _coconut_sentinel  #645 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #645 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #645 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_19  #645 (line in Coconut source)
                if not _coconut_match_kwargs:  #645 (line in Coconut source)
                    _coconut_match_check_3 = True  #645 (line in Coconut source)
            if _coconut_match_check_3:  #645 (line in Coconut source)
                end = _coconut_match_set_name_end  #645 (line in Coconut source)

                return [Route((), end, lambda server, _: server),]  #645 (line in Coconut source)



        if _coconut_match_check_3 is False:  #631 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def routesOf:', _coconut_match_args)  #631 (line in Coconut source)




if TYPE_CHECKING:  #648 (line in Coconut source)
    @_coconut_tco  #648 (line in Coconut source)
    def eachRoute(api: Api[T.Any, T.Any], state: T.Any, kind: str, always: bool, supply: _coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...], T.Any], T.Any], finish: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #648 (line in Coconut source)
        """
    What an API's client is, or all its links: whatever finish makes at the end
    of each route, from a state that supply(part, args, state) has been through
    for each part. A path with arguments (or any that has an endpoint after it,
    if always) is a function of them.
    """  #648 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #648 (line in Coconut source)
else:  #648 (line in Coconut source)
    @_coconut_tco  #648 (line in Coconut source)
    @_coconut_match_params('0 api, state, kind, always, supply, finish', {"api": 'Api[T.Any, T.Any]', "state": 'T.Any', "kind": 'str', "always": 'bool', "supply": '_coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...], T.Any], T.Any]', "finish": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "return": 'T.Any'})  #654 (line in Coconut source)
    def eachRoute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #648 (line in Coconut source)
        """
    What an API's client is, or all its links: whatever finish makes at the end
    of each route, from a state that supply(part, args, state) has been through
    for each part. A path with arguments (or any that has an endpoint after it,
    if always) is a function of them.
    """  #648 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #648 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #648 (line in Coconut source)

        if TYPE_CHECKING:  #648 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #648 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #648 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #648 (line in Coconut source)
        if not _coconut_match_check_4:  #663 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #663 (line in Coconut source)
            if TYPE_CHECKING:  #663 (line in Coconut source)
                _coconut_match_set_name_apis = _coconut_sentinel  #663 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #663 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_sentinel  #663 (line in Coconut source)
                _coconut_match_set_name_always = _coconut_sentinel  #663 (line in Coconut source)
                _coconut_match_set_name_supply = _coconut_sentinel  #663 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #663 (line in Coconut source)
                apis = _coconut_sentinel  #663 (line in Coconut source)
                state = _coconut_sentinel  #663 (line in Coconut source)
                kind = _coconut_sentinel  #663 (line in Coconut source)
                always = _coconut_sentinel  #663 (line in Coconut source)
                supply = _coconut_sentinel  #663 (line in Coconut source)
                finish = _coconut_sentinel  #663 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #663 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #663 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #663 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #663 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #663 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #663 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #663 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Several):  #663 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_20, Several, 'Several', 1)  #663 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_21  #663 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_22  #663 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_23  #663 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_24  #663 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_25  #663 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #663 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_26[0]  #663 (line in Coconut source)
                        if not _coconut_match_kwargs:  #663 (line in Coconut source)
                            _coconut_match_check_4 = True  #663 (line in Coconut source)
            if _coconut_match_check_4:  #663 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #663 (line in Coconut source)
                state = _coconut_match_set_name_state  #663 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #663 (line in Coconut source)
                always = _coconut_match_set_name_always  #663 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #663 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #663 (line in Coconut source)

                return tuple((eachRoute(api, state, kind, always, supply, finish) for api in apis))  #664 (line in Coconut source)

        if not _coconut_match_check_4:  #665 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #665 (line in Coconut source)
            if TYPE_CHECKING:  #665 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #665 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_sentinel  #665 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #665 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_sentinel  #665 (line in Coconut source)
                _coconut_match_set_name_always = _coconut_sentinel  #665 (line in Coconut source)
                _coconut_match_set_name_supply = _coconut_sentinel  #665 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #665 (line in Coconut source)
                api = _coconut_sentinel  #665 (line in Coconut source)
                state = _coconut_sentinel  #665 (line in Coconut source)
                kind = _coconut_sentinel  #665 (line in Coconut source)
                always = _coconut_sentinel  #665 (line in Coconut source)
                supply = _coconut_sentinel  #665 (line in Coconut source)
                finish = _coconut_sentinel  #665 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len <= 6) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #665 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #665 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #665 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #665 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #665 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #665 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #665 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, NamedRoutes):  #665 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_27  #665 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_28  #665 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_29  #665 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_30  #665 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_31  #665 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_32  #665 (line in Coconut source)
                    if not _coconut_match_kwargs:  #665 (line in Coconut source)
                        _coconut_match_check_4 = True  #665 (line in Coconut source)
            if _coconut_match_check_4:  #665 (line in Coconut source)
                api = _coconut_match_set_name_api  #665 (line in Coconut source)
                state = _coconut_match_set_name_state  #665 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #665 (line in Coconut source)
                always = _coconut_match_set_name_always  #665 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #665 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #665 (line in Coconut source)

                return _coconut_tail_call_of(_types.SimpleNamespace)(**{  #665 (line in Coconut source)
                    name: eachRoute(inner, state, kind, always, supply, finish) for name, inner in api.named().items()})  #666 (line in Coconut source)

        if not _coconut_match_check_4:  #668 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #668 (line in Coconut source)
            if TYPE_CHECKING:  #668 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #668 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_sentinel  #668 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_sentinel  #668 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #668 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_sentinel  #668 (line in Coconut source)
                _coconut_match_set_name_always = _coconut_sentinel  #668 (line in Coconut source)
                _coconut_match_set_name_supply = _coconut_sentinel  #668 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #668 (line in Coconut source)
                parts = _coconut_sentinel  #668 (line in Coconut source)
                api = _coconut_sentinel  #668 (line in Coconut source)
                state = _coconut_sentinel  #668 (line in Coconut source)
                kind = _coconut_sentinel  #668 (line in Coconut source)
                always = _coconut_sentinel  #668 (line in Coconut source)
                supply = _coconut_sentinel  #668 (line in Coconut source)
                finish = _coconut_sentinel  #668 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #668 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #668 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #668 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #668 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #668 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #668 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #668 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Under):  #668 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_33, Under, 'Under', 2)  #668 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_34  #668 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_35  #668 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_36  #668 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_37  #668 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_38  #668 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #668 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_39[0]  #668 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_39[1]  #668 (line in Coconut source)
                        if not _coconut_match_kwargs:  #668 (line in Coconut source)
                            _coconut_match_check_4 = True  #668 (line in Coconut source)
            if _coconut_match_check_4:  #668 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #668 (line in Coconut source)
                api = _coconut_match_set_name_api  #668 (line in Coconut source)
                state = _coconut_match_set_name_state  #668 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #668 (line in Coconut source)
                always = _coconut_match_set_name_always  #668 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #668 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #668 (line in Coconut source)

                ends = (isinstance)(api, Endpoint)  #669 (line in Coconut source)
                after = lambda args: _after(parts, _checked(parts, kind, args), state, kind, supply)  #670 (line in Coconut source)
                rest = lambda args: finish(api, after(args)) if ends else eachRoute(api, after(args), kind, always, supply, finish)  #671 (line in Coconut source)
                if countArgs(parts, kind) or (ends and always):  #672 (line in Coconut source)
                    return (lambda *args: rest(args))  #672 (line in Coconut source)
                return _coconut_tail_call_of(rest)(())  #672 (line in Coconut source)

        if not _coconut_match_check_4:  #673 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #673 (line in Coconut source)
            if TYPE_CHECKING:  #673 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #673 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #673 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #673 (line in Coconut source)
                _coconut_match_set_name_always = _coconut_sentinel  #673 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #673 (line in Coconut source)
                end = _coconut_sentinel  #673 (line in Coconut source)
                state = _coconut_sentinel  #673 (line in Coconut source)
                always = _coconut_sentinel  #673 (line in Coconut source)
                finish = _coconut_sentinel  #673 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("end" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ("always" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #673 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Endpoint):  #673 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #673 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #673 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_args[3]  #673 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #673 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_40  #673 (line in Coconut source)
                    if not _coconut_match_kwargs:  #673 (line in Coconut source)
                        _coconut_match_check_4 = True  #673 (line in Coconut source)
            if _coconut_match_check_4:  #673 (line in Coconut source)
                end = _coconut_match_set_name_end  #673 (line in Coconut source)
                state = _coconut_match_set_name_state  #673 (line in Coconut source)
                always = _coconut_match_set_name_always  #673 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #673 (line in Coconut source)

                if always:  #674 (line in Coconut source)
                    return (lambda: finish(end, state))  #674 (line in Coconut source)
                return _coconut_tail_call_of(finish)(end, state)  #674 (line in Coconut source)

        if not _coconut_match_check_4:  #676 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #676 (line in Coconut source)
            if TYPE_CHECKING:  #676 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #676 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #676 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #676 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #676 (line in Coconut source)
                end = _coconut_sentinel  #676 (line in Coconut source)
                state = _coconut_sentinel  #676 (line in Coconut source)
                finish = _coconut_sentinel  #676 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("end" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #676 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #676 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #676 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #676 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_match_temp_41  #676 (line in Coconut source)
                if not _coconut_match_kwargs:  #676 (line in Coconut source)
                    _coconut_match_check_4 = True  #676 (line in Coconut source)
            if _coconut_match_check_4:  #676 (line in Coconut source)
                end = _coconut_match_set_name_end  #676 (line in Coconut source)
                state = _coconut_match_set_name_state  #676 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #676 (line in Coconut source)

                return _coconut_tail_call_of(finish)(end, state)  #676 (line in Coconut source)



        if _coconut_match_check_4 is False:  #648 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eachRoute:', _coconut_match_args)  #648 (line in Coconut source)




if TYPE_CHECKING:  #679 (line in Coconut source)
    @_coconut_tco  #679 (line in Coconut source)
    def hoistRoutes(api: Api[T.Any, T.Any], kind: str, nat: _coconut.typing.Callable[[T.Any], T.Any], handlers: T.Any) -> T.Any:  #679 (line in Coconut source)
        """
    An API's server or client (whose arguments are of a kind that's "serverArgs"
    or "clientArgs"), with nat done to whatever each of its functions gives.
    """  #679 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #679 (line in Coconut source)
else:  #679 (line in Coconut source)
    @_coconut_tco  #679 (line in Coconut source)
    @_coconut_match_params('0 api, kind, nat, handlers', {"api": 'Api[T.Any, T.Any]', "kind": 'str', "nat": '_coconut.typing.Callable[[T.Any], T.Any]', "handlers": 'T.Any', "return": 'T.Any'})  #683 (line in Coconut source)
    def hoistRoutes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #679 (line in Coconut source)
        """
    An API's server or client (whose arguments are of a kind that's "serverArgs"
    or "clientArgs"), with nat done to whatever each of its functions gives.
    """  #679 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #679 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #679 (line in Coconut source)

        if TYPE_CHECKING:  #679 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #679 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #679 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #679 (line in Coconut source)
        if not _coconut_match_check_5:  #685 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #685 (line in Coconut source)
            if TYPE_CHECKING:  #685 (line in Coconut source)
                _coconut_match_set_name_apis = _coconut_sentinel  #685 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_sentinel  #685 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_sentinel  #685 (line in Coconut source)
                _coconut_match_set_name_handlers = _coconut_sentinel  #685 (line in Coconut source)
                apis = _coconut_sentinel  #685 (line in Coconut source)
                kind = _coconut_sentinel  #685 (line in Coconut source)
                nat = _coconut_sentinel  #685 (line in Coconut source)
                handlers = _coconut_sentinel  #685 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #685 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #685 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #685 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #685 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #685 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Several):  #685 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_42, Several, 'Several', 1)  #685 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_43  #685 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_44  #685 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_45  #685 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #685 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_46[0]  #685 (line in Coconut source)
                        if not _coconut_match_kwargs:  #685 (line in Coconut source)
                            _coconut_match_check_5 = True  #685 (line in Coconut source)
            if _coconut_match_check_5:  #685 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #685 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #685 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #685 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #685 (line in Coconut source)

                return tuple((hoistRoutes(api, kind, nat, one) for api, one in zip(apis, handlers)))  #686 (line in Coconut source)

        if not _coconut_match_check_5:  #687 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #687 (line in Coconut source)
            if TYPE_CHECKING:  #687 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #687 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_sentinel  #687 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_sentinel  #687 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_sentinel  #687 (line in Coconut source)
                _coconut_match_set_name_handlers = _coconut_sentinel  #687 (line in Coconut source)
                api = _coconut_sentinel  #687 (line in Coconut source)
                kind = _coconut_sentinel  #687 (line in Coconut source)
                nat = _coconut_sentinel  #687 (line in Coconut source)
                handlers = _coconut_sentinel  #687 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #687 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #687 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #687 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #687 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #687 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, NamedRoutes):  #687 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_47  #687 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_48  #687 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_49  #687 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_50  #687 (line in Coconut source)
                    if not _coconut_match_kwargs:  #687 (line in Coconut source)
                        _coconut_match_check_5 = True  #687 (line in Coconut source)
            if _coconut_match_check_5:  #687 (line in Coconut source)
                api = _coconut_match_set_name_api  #687 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #687 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #687 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #687 (line in Coconut source)

                return _coconut_tail_call_of(_types.SimpleNamespace)(**{  #687 (line in Coconut source)
                    name: hoistRoutes(inner, kind, nat, getattr(handlers, name)) for name, inner in api.named().items()})  #688 (line in Coconut source)

        if not _coconut_match_check_5:  #690 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #690 (line in Coconut source)
            if TYPE_CHECKING:  #690 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #690 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_sentinel  #690 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #690 (line in Coconut source)
                nat = _coconut_sentinel  #690 (line in Coconut source)
                handler = _coconut_sentinel  #690 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #690 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #690 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #690 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #690 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Under):  #690 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_match_temp_51, Under, 'Under', 2)  #690 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_52  #690 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_53  #690 (line in Coconut source)
                    if (_coconut_match_temp_54 is not None) and ((isinstance)(_coconut_match_temp_54[1], Endpoint)):  #690 (line in Coconut source)
                        if not _coconut_match_kwargs:  #690 (line in Coconut source)
                            _coconut_match_check_5 = True  #690 (line in Coconut source)
            if _coconut_match_check_5:  #690 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #690 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #690 (line in Coconut source)

                return lambda *args: nat(handler(*args))  #690 (line in Coconut source)

        if not _coconut_match_check_5:  #691 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #691 (line in Coconut source)
            if TYPE_CHECKING:  #691 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #691 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_sentinel  #691 (line in Coconut source)
                _coconut_match_set_name_api = _coconut_sentinel  #691 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_sentinel  #691 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_sentinel  #691 (line in Coconut source)
                _coconut_match_set_name_handlers = _coconut_sentinel  #691 (line in Coconut source)
                parts = _coconut_sentinel  #691 (line in Coconut source)
                api = _coconut_sentinel  #691 (line in Coconut source)
                kind = _coconut_sentinel  #691 (line in Coconut source)
                nat = _coconut_sentinel  #691 (line in Coconut source)
                handlers = _coconut_sentinel  #691 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #691 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #691 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #691 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #691 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #691 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Under):  #691 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_55, Under, 'Under', 2)  #691 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_56  #691 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_57  #691 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_58  #691 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #691 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_59[0]  #691 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_59[1]  #691 (line in Coconut source)
                        if not _coconut_match_kwargs:  #691 (line in Coconut source)
                            _coconut_match_check_5 = True  #691 (line in Coconut source)
            if _coconut_match_check_5:  #691 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #691 (line in Coconut source)
                api = _coconut_match_set_name_api  #691 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #691 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #691 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #691 (line in Coconut source)

                go = _coconut_partial(hoistRoutes, api, kind, nat)  #692 (line in Coconut source)
                if countArgs(parts, kind):  #693 (line in Coconut source)
                    return (lambda *args: go(handlers(*args)))  #693 (line in Coconut source)
                return _coconut_tail_call_of(go)(handlers)  #693 (line in Coconut source)

        if not _coconut_match_check_5:  #694 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #694 (line in Coconut source)
            if TYPE_CHECKING:  #694 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #694 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_sentinel  #694 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #694 (line in Coconut source)
                nat = _coconut_sentinel  #694 (line in Coconut source)
                handler = _coconut_sentinel  #694 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #694 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Endpoint):  #694 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #694 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #694 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_60  #694 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_61  #694 (line in Coconut source)
                    if not _coconut_match_kwargs:  #694 (line in Coconut source)
                        _coconut_match_check_5 = True  #694 (line in Coconut source)
            if _coconut_match_check_5:  #694 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #694 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #694 (line in Coconut source)

                return lambda: nat(handler())  #694 (line in Coconut source)

        if not _coconut_match_check_5:  #695 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #695 (line in Coconut source)
            if TYPE_CHECKING:  #695 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #695 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_sentinel  #695 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #695 (line in Coconut source)
                nat = _coconut_sentinel  #695 (line in Coconut source)
                handler = _coconut_sentinel  #695 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #695 (line in Coconut source)
                if _coconut_match_args[1] == "clientArgs":  #695 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #695 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #695 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #695 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Raw):  #695 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_62, Raw, 'Raw', 0)  #695 (line in Coconut source)
                        _coconut_match_set_name_nat = _coconut_match_temp_63  #695 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_64  #695 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #695 (line in Coconut source)
                            if not _coconut_match_kwargs:  #695 (line in Coconut source)
                                _coconut_match_check_5 = True  #695 (line in Coconut source)
            if _coconut_match_check_5:  #695 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #695 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #695 (line in Coconut source)

                return lambda method: nat(handler(method))  #695 (line in Coconut source)

        if not _coconut_match_check_5:  #696 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #696 (line in Coconut source)
            if TYPE_CHECKING:  #696 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #696 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #696 (line in Coconut source)
                handler = _coconut_sentinel  #696 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #696 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #696 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_66  #696 (line in Coconut source)
                if not _coconut_match_kwargs:  #696 (line in Coconut source)
                    _coconut_match_check_5 = True  #696 (line in Coconut source)
            if _coconut_match_check_5:  #696 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #696 (line in Coconut source)

                return handler  #696 (line in Coconut source)



        if _coconut_match_check_5 is False:  #679 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hoistRoutes:', _coconut_match_args)  #679 (line in Coconut source)




def _checked(parts: T.Tuple[T.Any, ...], kind: str, args: T.Tuple[T.Any, ...]) -> T.Tuple[T.Any, ...]:  #699 (line in Coconut source)
    wants = [part for part in parts if countArgs((part,), kind)]  #700 (line in Coconut source)
    if len(args) != len(wants):  #701 (line in Coconut source)
        raise TypeError(  #702 (line in Coconut source)
            f"this route takes {len(wants)} arguments ({', '.join(map(repr, wants))}), but {len(args)} were given")  #703 (line in Coconut source)
    return args  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #699 (line in Coconut source)


if TYPE_CHECKING:  #708 (line in Coconut source)
    @_coconut_tco  #708 (line in Coconut source)
    def _after(parts: T.Any, args: T.Any, state: T.Any, kind: str, supply: T.Any) -> T.Any:  #708 (line in Coconut source)
        """The state that supply makes from these parts and their arguments."""  #708 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #708 (line in Coconut source)
else:  #708 (line in Coconut source)
    @_coconut_tco  #708 (line in Coconut source)
    @_coconut_match_params('1 parts, args, state, kind, supply', {"parts": 'T.Any', "args": 'T.Any', "state": 'T.Any', "kind": 'str', "supply": 'T.Any', "return": 'T.Any'})  #709 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #708 (line in Coconut source)
        """The state that supply makes from these parts and their arguments."""  #708 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #708 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #708 (line in Coconut source)
        while True:  #708 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #708 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #708 (line in Coconut source)

            if TYPE_CHECKING:  #708 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #708 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #708 (line in Coconut source)
            if not _coconut_match_check_6:  #711 (line in Coconut source)
                if TYPE_CHECKING:  #711 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_sentinel  #711 (line in Coconut source)
                    state = _coconut_sentinel  #711 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("state" not in _coconut_match_kwargs):  #711 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #711 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[2]  #711 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) == 0):  #711 (line in Coconut source)
                        if not _coconut_match_kwargs:  #711 (line in Coconut source)
                            _coconut_match_check_6 = True  #711 (line in Coconut source)
                if _coconut_match_check_6:  #711 (line in Coconut source)
                    state = _coconut_match_set_name_state  #711 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #711 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _after:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #711 (line in Coconut source)

                    return state  #711 (line in Coconut source)

            if not _coconut_match_check_6:  #712 (line in Coconut source)
                if TYPE_CHECKING:  #712 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #712 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut_sentinel  #712 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #712 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #712 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_sentinel  #712 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_sentinel  #712 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_sentinel  #712 (line in Coconut source)
                    part = _coconut_sentinel  #712 (line in Coconut source)
                    rest = _coconut_sentinel  #712 (line in Coconut source)
                    args = _coconut_sentinel  #712 (line in Coconut source)
                    state = _coconut_sentinel  #712 (line in Coconut source)
                    kind = _coconut_sentinel  #712 (line in Coconut source)
                    supply = _coconut_sentinel  #712 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)):  #712 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #712 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #712 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #712 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("kind")  #712 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #712 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) >= 1):  #712 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_68[0]  #712 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_69  #712 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_temp_70  #712 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_71  #712 (line in Coconut source)
                        _coconut_match_set_name_supply = _coconut_match_temp_72  #712 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut.tuple(_coconut_match_temp_68)[1:]  #712 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_73  #712 (line in Coconut source)
                        if not _coconut_match_kwargs:  #712 (line in Coconut source)
                            _coconut_match_check_6 = True  #712 (line in Coconut source)
                if _coconut_match_check_6:  #712 (line in Coconut source)
                    part = _coconut_match_set_name_part  #712 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #712 (line in Coconut source)
                    args = _coconut_match_set_name_args  #712 (line in Coconut source)
                    state = _coconut_match_set_name_state  #712 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #712 (line in Coconut source)
                    supply = _coconut_match_set_name_supply  #712 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #712 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _after:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #712 (line in Coconut source)

                    n = countArgs((part,), kind)  #713 (line in Coconut source)
                    try:  #714 (line in Coconut source)
                        _coconut_tre_check_0 = _after is _coconut_recursive_func_0  #714 (line in Coconut source)
                    except _coconut.NameError:  #714 (line in Coconut source)
                        _coconut_tre_check_0 = False  #714 (line in Coconut source)
                    if _coconut_tre_check_0:  #714 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(rest, args[n:], supply(part, args[:n], state), kind, supply)  #714 (line in Coconut source)
                        continue  #714 (line in Coconut source)
                    else:  #714 (line in Coconut source)
                        return _coconut_tail_call_of(_after)(rest, args[n:], supply(part, args[:n], state), kind, supply)  #714 (line in Coconut source)




            if _coconut_match_check_6 is False:  #708 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _after:', _coconut_match_args)  #708 (line in Coconut source)
            return None  #708 (line in Coconut source)

    _coconut_recursive_func_0 = _after  #708 (line in Coconut source)



__all__ = [  #717 (line in Coconut source)
    "Api",  #718 (line in Coconut source)
    "Endpoint",  #719 (line in Coconut source)
    "Several",  #720 (line in Coconut source)
    "Under",  #721 (line in Coconut source)
    "Combinator",  #722 (line in Coconut source)
    "Steps",  #723 (line in Coconut source)
    "CaptureOf",  #724 (line in Coconut source)
    "Capture",  #725 (line in Coconut source)
    "Capture_",  #726 (line in Coconut source)
    "CaptureAll",  #727 (line in Coconut source)
    "QueryParamOf",  #728 (line in Coconut source)
    "QueryParam",  #729 (line in Coconut source)
    "QueryParam_",  #730 (line in Coconut source)
    "QueryParams",  #731 (line in Coconut source)
    "QueryFlag",  #732 (line in Coconut source)
    "QueryString",  #733 (line in Coconut source)
    "HeaderOf",  #734 (line in Coconut source)
    "Header",  #735 (line in Coconut source)
    "Header_",  #736 (line in Coconut source)
    "Host",  #737 (line in Coconut source)
    "ReqBodyOf",  #738 (line in Coconut source)
    "ReqBody",  #739 (line in Coconut source)
    "ReqBody_",  #740 (line in Coconut source)
    "RemoteHost",  #741 (line in Coconut source)
    "IsSecure",  #742 (line in Coconut source)
    "HttpVersion",  #743 (line in Coconut source)
    "Vault",  #744 (line in Coconut source)
    "WithResource",  #745 (line in Coconut source)
    "Summary",  #746 (line in Coconut source)
    "Description",  #747 (line in Coconut source)
    "Fragment",  #748 (line in Coconut source)
    "WithNamedContext",  #749 (line in Coconut source)
    "BasicAuthData",  #750 (line in Coconut source)
    "BasicAuth",  #751 (line in Coconut source)
    "AuthenticatedRequest",  #752 (line in Coconut source)
    "AuthProtect",  #753 (line in Coconut source)
    "Verb",  #754 (line in Coconut source)
    "VerbOf",  #755 (line in Coconut source)
    "Get",  #756 (line in Coconut source)
    "Post",  #757 (line in Coconut source)
    "Put",  #758 (line in Coconut source)
    "Delete",  #759 (line in Coconut source)
    "Patch",  #760 (line in Coconut source)
    "PostCreated",  #761 (line in Coconut source)
    "PutCreated",  #762 (line in Coconut source)
    "GetAccepted",  #763 (line in Coconut source)
    "PostAccepted",  #764 (line in Coconut source)
    "DeleteAccepted",  #765 (line in Coconut source)
    "PatchAccepted",  #766 (line in Coconut source)
    "PutAccepted",  #767 (line in Coconut source)
    "GetNonAuthoritative",  #768 (line in Coconut source)
    "PostNonAuthoritative",  #769 (line in Coconut source)
    "DeleteNonAuthoritative",  #770 (line in Coconut source)
    "PatchNonAuthoritative",  #771 (line in Coconut source)
    "PutNonAuthoritative",  #772 (line in Coconut source)
    "GetResetContent",  #773 (line in Coconut source)
    "PostResetContent",  #774 (line in Coconut source)
    "GetPartialContent",  #775 (line in Coconut source)
    "NoContentVerb",  #776 (line in Coconut source)
    "GetNoContent",  #777 (line in Coconut source)
    "PostNoContent",  #778 (line in Coconut source)
    "DeleteNoContent",  #779 (line in Coconut source)
    "PatchNoContent",  #780 (line in Coconut source)
    "PutNoContent",  #781 (line in Coconut source)
    "WithStatus",  #782 (line in Coconut source)
    "UVerb",  #783 (line in Coconut source)
    "Raw",  #784 (line in Coconut source)
    "EmptyAPI",  #785 (line in Coconut source)
    "NamedRoutes",  #786 (line in Coconut source)
    "StreamOf",  #787 (line in Coconut source)
    "Stream",  #788 (line in Coconut source)
    "StreamGet",  #789 (line in Coconut source)
    "StreamPost",  #790 (line in Coconut source)
    "StreamBody",  #791 (line in Coconut source)
    "Route",  #792 (line in Coconut source)
    "countArgs",  #793 (line in Coconut source)
    "routesOf",  #794 (line in Coconut source)
    "eachRoute",  #795 (line in Coconut source)
    "hoistRoutes"]  #796 (line in Coconut source)
