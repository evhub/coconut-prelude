#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaa122f52

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Servant/API/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.API.Internal: what an API is made of. It's all exported by Servant.API.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import types as _types  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
from prelude.Servant.API.Modifiers import Modifier  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Modifiers  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Optional  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Required  #15 (line in Coconut source)
from prelude.Servant.API.Modifiers import Strict  #15 (line in Coconut source)
from prelude.Servant.Internal import ClientM  #23 (line in Coconut source)
from prelude.Servant.Internal import Handler  #23 (line in Coconut source)
from prelude.Servant.Internal import Response  #23 (line in Coconut source)
from prelude.typevars import TypeForm  #24 (line in Coconut source)
import prelude.Data.Vault.Lazy as _Vault  #25 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    _None = _coconut.TypeAliasType("_None", '(_coconut.typing.Tuple[()])')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _None = _coconut_type_alias('_None', '(_coconut.typing.Tuple[()])', _coconut.globals())  #27 (line in Coconut source)


# APIs:


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_Ss_0 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_0")  #49 (line in Coconut source)
_coconut_typevar_Cs_0 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_0")  #49 (line in Coconut source)
_coconut_typevar_S2_0 = _coconut.typing.TypeVar("_coconut_typevar_S2_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_C2_0 = _coconut.typing.TypeVar("_coconut_typevar_C2_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_S2_1 = _coconut.typing.TypeVar("_coconut_typevar_S2_1", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_C2_1 = _coconut.typing.TypeVar("_coconut_typevar_C2_1", infer_variance=True)  #55 (line in Coconut source)
class Api(_coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_C_0]):  #32 (line in Coconut source)
    """
    An API, whose server is an S, and whose client is a C: Haskell's ServerT api
    Handler and Client ClientM api.

    A route's are functions of its arguments, in the order they're written, to
    a Handler and to a ClientM. For several APIs, they're tuples.
    """  #39 (line in Coconut source)

    def _served_by(self, _: _coconut_typevar_S_0, /) -> None:  #41 (line in Coconut source)
        """(For type checkers: whatever is a server for this has to be an S.)"""  #42 (line in Coconut source)


    def __rtruediv__(self, path: str) -> Api[_coconut_typevar_S_0, _coconut_typevar_C_0]:  #44 (line in Coconut source)
        return T.cast(  #44 (line in Coconut source)
            T.Any, Under(_parts(path), self))  #45 (line in Coconut source)


    @T.overload  #48 (line in Coconut source)
    def __or__(  #49 (line in Coconut source)
        self: Several[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_0]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_0]]],  #50 (line in Coconut source)
        other: Api[_coconut_typevar_S2_0, _coconut_typevar_C2_0]  #51 (line in Coconut source)
        ) -> Several[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_0], _coconut_typevar_S2_0], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_0], _coconut_typevar_C2_0]]:  #52 (line in Coconut source)
        ...  #49 (line in Coconut source)


    @T.overload  #54 (line in Coconut source)
    def __or__(self, other: Api[_coconut_typevar_S2_1, _coconut_typevar_C2_1]) -> Several[(_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_S2_1]), (_coconut.typing.Tuple[_coconut_typevar_C_0, _coconut_typevar_C2_1])]:  #55 (line in Coconut source)
        ...  #55 (line in Coconut source)


    def __or__(self, other: T.Any) -> T.Any:  #57 (line in Coconut source)
        return Several((*self.apis, other) if (isinstance)(self, Several) else (self, other))  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #58 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #61 (line in Coconut source)
class Endpoint(Api[T.Callable[[], Handler[_coconut_typevar_A_0]], T.Callable[[], ClientM[_coconut_typevar_A_0]]], _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
    """What comes at the end of a route, and says what it results in."""  #62 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #65 (line in Coconut source)
if TYPE_CHECKING:  #65 (line in Coconut source)
    class _coconut_data_fields_Several(_coconut.typing.Tuple['T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_C_1]):  #65 (line in Coconut source)
        __match_args__ = ('apis',)  #65 (line in Coconut source)
        def __new__(cls, apis: 'T.Tuple[T.Any, ...]') -> 'Several[_coconut.typing.Any, _coconut.typing.Any]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def apis(self) -> 'T.Tuple[T.Any, ...]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    class _coconut_data_fields_Several(_coconut.NamedTuple("Several", [("apis", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_C_1]):  #65 (line in Coconut source)
        __slots__ = ()  #65 (line in Coconut source)
class Several(_coconut_data_fields_Several[_coconut_typevar_S_1, _coconut_typevar_C_1], Api[_coconut_typevar_S_1, _coconut_typevar_C_1], _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_C_1]):  #65 (line in Coconut source)
    """
    data a :<|> b = a :<|> b
    -- one API or another, written as a | b (or a | b | c, whose server is a
    --  tuple of three)
    """  #70 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('apis',)  #65 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        apis: T.Tuple[T.Any, ...]  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (apis,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('apis',))  #65 (line in Coconut source)

_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #73 (line in Coconut source)
if TYPE_CHECKING:  #73 (line in Coconut source)
    class _coconut_data_fields_Under(_coconut.typing.Tuple['T.Tuple[T.Any, ...]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_C_2]):  #73 (line in Coconut source)
        __match_args__ = ('path', 'api')  #73 (line in Coconut source)
        def __new__(cls, path: 'T.Tuple[T.Any, ...]', api: 'T.Any') -> 'Under[_coconut.typing.Any, _coconut.typing.Any]':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def path(self) -> 'T.Tuple[T.Any, ...]':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def api(self) -> 'T.Any':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    class _coconut_data_fields_Under(_coconut.NamedTuple("Under", [("path", 'T.Tuple[T.Any, ...]'), ("api", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_C_2]):  #73 (line in Coconut source)
        __slots__ = ()  #73 (line in Coconut source)
class Under(_coconut_data_fields_Under[_coconut_typevar_S_2, _coconut_typevar_C_2], Api[_coconut_typevar_S_2, _coconut_typevar_C_2], _coconut.typing.Generic[_coconut_typevar_S_2, _coconut_typevar_C_2]):  #73 (line in Coconut source)
    """
    data path :> api
    -- an API with something before it, written as path / api
    """  #77 (line in Coconut source)


    # What can come before an endpoint:


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('path', 'api')  #73 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        path: T.Tuple[T.Any, ...]  #73 (line in Coconut source)
        api: T.Any  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, api,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'api'))  #73 (line in Coconut source)

_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_Ss_1 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_1")  # pyright: ignore[reportOverlappingOverload]  #100 (line in Coconut source)
_coconut_typevar_Cs_1 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_1")  # pyright: ignore[reportOverlappingOverload]  #100 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #100 (line in Coconut source)
_coconut_typevar_S2_2 = _coconut.typing.TypeVar("_coconut_typevar_S2_2", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #105 (line in Coconut source)
_coconut_typevar_C2_2 = _coconut.typing.TypeVar("_coconut_typevar_C2_2", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #105 (line in Coconut source)
_coconut_typevar_Ss_2 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_2")  # pyright: ignore[reportOverlappingOverload]  #110 (line in Coconut source)
_coconut_typevar_S2_3 = _coconut.typing.TypeVar("_coconut_typevar_S2_3", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #110 (line in Coconut source)
_coconut_typevar_C2_3 = _coconut.typing.TypeVar("_coconut_typevar_C2_3", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #110 (line in Coconut source)
_coconut_typevar_Cs_2 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_2")  # pyright: ignore[reportOverlappingOverload]  #115 (line in Coconut source)
_coconut_typevar_S2_4 = _coconut.typing.TypeVar("_coconut_typevar_S2_4", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #115 (line in Coconut source)
_coconut_typevar_C2_4 = _coconut.typing.TypeVar("_coconut_typevar_C2_4", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #115 (line in Coconut source)
_coconut_typevar_Ss_3 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_3")  #120 (line in Coconut source)
_coconut_typevar_Cs_3 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_3")  #120 (line in Coconut source)
_coconut_typevar_S2_5 = _coconut.typing.TypeVar("_coconut_typevar_S2_5", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_C2_5 = _coconut.typing.TypeVar("_coconut_typevar_C2_5", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_Ss_4 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_4")  #129 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #129 (line in Coconut source)
_coconut_typevar_Ss_5 = _coconut.typing.TypeVarTuple("_coconut_typevar_Ss_5")  #135 (line in Coconut source)
_coconut_typevar_Cs_4 = _coconut.typing.TypeVarTuple("_coconut_typevar_Cs_4")  #135 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #135 (line in Coconut source)
class Combinator(_coconut.typing.Generic[_coconut_typevar_S_3, _coconut_typevar_C_3]):  #83 (line in Coconut source)
    """
    A part of a route that isn't its end. S and C are tuples of the types of the
    arguments that a server and a client have for it (none, or one). A new one
    is a subclass that has these numbers, and the methods that Servant.Server,
    Servant.Client, and Servant.Links ask for.
    """  #89 (line in Coconut source)

    serverArgs: int = 1  #91 (line in Coconut source)
    clientArgs: int = 1  #92 (line in Coconut source)
    linkArgs: int = 0  #93 (line in Coconut source)

    def __rtruediv__(self, path: str) -> Combinator[_coconut_typevar_S_3, _coconut_typevar_C_3]:  #95 (line in Coconut source)
        return Steps(  #95 (line in Coconut source)
            (*_parts(path), *_parts(self)))  #96 (line in Coconut source)


    @T.overload  #99 (line in Coconut source)
    def __truediv__(self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_1]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_1]]], other: Endpoint[_coconut_typevar_A_1]) -> Api[T.Callable[[*_coconut_typevar_Ss_1,], Handler[_coconut_typevar_A_1]], T.Callable[[*_coconut_typevar_Cs_1,], ClientM[_coconut_typevar_A_1]]]:  # pyright: ignore[reportOverlappingOverload]  #100 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #100 (line in Coconut source)


    @T.overload  #104 (line in Coconut source)
    def __truediv__(self: Combinator[_None, _None], other: Api[_coconut_typevar_S2_2, _coconut_typevar_C2_2]) -> Api[_coconut_typevar_S2_2, _coconut_typevar_C2_2]:  # pyright: ignore[reportOverlappingOverload]  #105 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #105 (line in Coconut source)


    @T.overload  #109 (line in Coconut source)
    def __truediv__(self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_2]], _None], other: Api[_coconut_typevar_S2_3, _coconut_typevar_C2_3]) -> Api[T.Callable[[*_coconut_typevar_Ss_2,], _coconut_typevar_S2_3], _coconut_typevar_C2_3]:  # pyright: ignore[reportOverlappingOverload]  #110 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #110 (line in Coconut source)


    @T.overload  #114 (line in Coconut source)
    def __truediv__(self: Combinator[_None, T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_2]]], other: Api[_coconut_typevar_S2_4, _coconut_typevar_C2_4]) -> Api[_coconut_typevar_S2_4, T.Callable[[*_coconut_typevar_Cs_2,], _coconut_typevar_C2_4]]:  # pyright: ignore[reportOverlappingOverload]  #115 (line in Coconut source)
        ...  # pyright: ignore[reportOverlappingOverload]  #115 (line in Coconut source)


    @T.overload  #119 (line in Coconut source)
    def __truediv__(  #120 (line in Coconut source)
        self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_3]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_3]]],  #121 (line in Coconut source)
        other: Api[_coconut_typevar_S2_5, _coconut_typevar_C2_5]  #122 (line in Coconut source)
        ) -> Api[T.Callable[[*_coconut_typevar_Ss_3,], _coconut_typevar_S2_5], T.Callable[[*_coconut_typevar_Cs_3,], _coconut_typevar_C2_5]]:  #123 (line in Coconut source)
        ...  #120 (line in Coconut source)


    @T.overload  #125 (line in Coconut source)
    def __truediv__(self, other: _coconut.typing.Union[str, Combinator[_None, _None]]) -> Combinator[_coconut_typevar_S_3, _coconut_typevar_C_3]:  #126 (line in Coconut source)
        ...  #126 (line in Coconut source)


    @T.overload  #128 (line in Coconut source)
    def __truediv__(  #129 (line in Coconut source)
        self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_4]], _coconut_typevar_C_3],  #130 (line in Coconut source)
        other: Combinator[(_coconut.typing.Tuple[_coconut_typevar_A_2,]), _None]  #131 (line in Coconut source)
        ) -> Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_4], _coconut_typevar_A_2], _coconut_typevar_C_3]:  #132 (line in Coconut source)
        ...  #129 (line in Coconut source)


    @T.overload  #134 (line in Coconut source)
    def __truediv__(  #135 (line in Coconut source)
        self: Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_5]], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_4]]],  #136 (line in Coconut source)
        other: Combinator[(_coconut.typing.Tuple[_coconut_typevar_A_3,]), (_coconut.typing.Tuple[_coconut_typevar_B_0,])]  #137 (line in Coconut source)
        ) -> Combinator[T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Ss_5], _coconut_typevar_A_3], T.Tuple[_coconut.typing.Unpack[_coconut_typevar_Cs_4], _coconut_typevar_B_0]]:  #138 (line in Coconut source)
        ...  #135 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> T.Any:  #140 (line in Coconut source)
        return (Under(_parts(self), other)  #142 (line in Coconut source)
            if (isinstance)(other, Api)  #143 (line in Coconut source)
            else Steps((*_parts(self), *_parts(other))))  #144 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #141 (line in Coconut source)

_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #148 (line in Coconut source)
if TYPE_CHECKING:  #148 (line in Coconut source)
    class _coconut_data_fields_Steps(_coconut.typing.Tuple['T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #148 (line in Coconut source)
        __match_args__ = ('parts',)  #148 (line in Coconut source)
        def __new__(cls, parts: 'T.Tuple[T.Any, ...]') -> 'Steps[_coconut.typing.Any, _coconut.typing.Any]':  #148 (line in Coconut source)
            raise _coconut.NotImplementedError()  #148 (line in Coconut source)
        @_coconut.property  #148 (line in Coconut source)
        def parts(self) -> 'T.Tuple[T.Any, ...]':  #148 (line in Coconut source)
            raise _coconut.NotImplementedError()  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    class _coconut_data_fields_Steps(_coconut.NamedTuple("Steps", [("parts", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #148 (line in Coconut source)
        __slots__ = ()  #148 (line in Coconut source)
class Steps(_coconut_data_fields_Steps[_coconut_typevar_S_4, _coconut_typevar_C_4], Combinator[_coconut_typevar_S_4, _coconut_typevar_C_4], _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #148 (line in Coconut source)
    """Several parts of a route."""  #149 (line in Coconut source)


    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('parts',)  #148 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #148 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #148 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        parts: T.Tuple[T.Any, ...]  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #148 (line in Coconut source)

if TYPE_CHECKING:  #152 (line in Coconut source)
    def _parts(path: T.Any) -> T.Tuple[T.Any, ...]:  #152 (line in Coconut source)
        """What a path is made of: names, and combinators."""  #152 (line in Coconut source)

        if _coconut.isinstance(path, str):  #155 (line in Coconut source)
            _coconut_case_path_0 = path  #155 (line in Coconut source)
            return tuple((name for name in _coconut_case_path_0.split("/") if name))  #155 (line in Coconut source)
        if _coconut.isinstance(path, Steps):  #156 (line in Coconut source)
            parts = path.parts  #156 (line in Coconut source)
            return parts  #156 (line in Coconut source)
        return (path,)  #157 (line in Coconut source)


else:  #152 (line in Coconut source)
    @_coconut_match_params('0 path', {"path": 'T.Any', "return": 'T.Tuple[T.Any, ...]'})  #152 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
        """What a path is made of: names, and combinators."""  #152 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #152 (line in Coconut source)
        if not _coconut_match_check_0:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #155 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #155 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_0  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                path = _coconut_match_set_name_path  #155 (line in Coconut source)

                return tuple((name for name in path.split("/") if name))  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Steps):  #156 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_1, Steps, 'Steps', 1)  #156 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #156 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_2[0]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_match_check_0:  #156 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #156 (line in Coconut source)

                return parts  #156 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #157 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_3  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_0 = True  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)
                path = _coconut_match_set_name_path  #157 (line in Coconut source)

                return (path,)  #157 (line in Coconut source)



        if _coconut_match_check_0 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)




_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #160 (line in Coconut source)
if TYPE_CHECKING:  #160 (line in Coconut source)
    class _coconut_data_fields_CaptureOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #160 (line in Coconut source)
        __match_args__ = ('mods', 'captureName', 'captureType')  #160 (line in Coconut source)
        def __new__(cls,  #160 (line in Coconut source)
            mods: 'Modifiers',  #161 (line in Coconut source)
            captureName: 'str',  #162 (line in Coconut source)
            captureType: 'T.Any') -> 'CaptureOf[_coconut.typing.Any, _coconut.typing.Any]':  #163 (line in Coconut source)
            raise _coconut.NotImplementedError()  #160 (line in Coconut source)
        @_coconut.property  #160 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #160 (line in Coconut source)
            raise _coconut.NotImplementedError()  #160 (line in Coconut source)
        @_coconut.property  #160 (line in Coconut source)
        def captureName(self) -> 'str':  #160 (line in Coconut source)
            raise _coconut.NotImplementedError()  #160 (line in Coconut source)
        @_coconut.property  #160 (line in Coconut source)
        def captureType(self) -> 'T.Any':  #160 (line in Coconut source)
            raise _coconut.NotImplementedError()  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    class _coconut_data_fields_CaptureOf(_coconut.NamedTuple("CaptureOf", [("mods", 'Modifiers'), ("captureName", 'str'), ("captureType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #160 (line in Coconut source)
        __slots__ = ()  #160 (line in Coconut source)
class CaptureOf(_coconut_data_fields_CaptureOf[_coconut_typevar_S_5, _coconut_typevar_C_5],  #160 (line in Coconut source)
    Combinator[_coconut_typevar_S_5, _coconut_typevar_C_5], _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #164 (line in Coconut source)
    """
    data Capture' mods sym a
    -- what a Capture is
    """  #168 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('mods', 'captureName', 'captureType')  #160 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        mods: Modifiers  #160 (line in Coconut source)
        captureName: str  #160 (line in Coconut source)
        captureType: T.Any  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, captureName, captureType,) = _coconut.data_field_getters(3)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)
    linkArgs = 1  #169 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'captureName', 'captureType'))  #169 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #172 (line in Coconut source)

def Capture(name: str, tp: TypeForm[_coconut_typevar_A_4]) -> CaptureOf[(_coconut.typing.Tuple[_coconut_typevar_A_4,]), (_coconut.typing.Tuple[_coconut_typevar_A_4,])]:  #172 (line in Coconut source)
    """
    type Capture = Capture' '[] :: Symbol -> Type -> Type
    -- part of the path, by way of Web.HttpApiData: "users" / Capture("id", int)
    """  #176 (line in Coconut source)
    return CaptureOf([], name, tp)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture)  #172 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #181 (line in Coconut source)

@T.overload  #180 (line in Coconut source)
def Capture_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Strict], T.Type[Required], Description])], name: str, tp: TypeForm[_coconut_typevar_A_5]) -> CaptureOf[(_coconut.typing.Tuple[_coconut_typevar_A_5,]), (_coconut.typing.Tuple[_coconut_typevar_A_5,])]:  # pyright: ignore[reportOverlappingOverload]  #181 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #181 (line in Coconut source)



_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #185 (line in Coconut source)

@T.overload  #184 (line in Coconut source)
def Capture_(  #185 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Lenient], T.Type[Required], Description])],  #186 (line in Coconut source)
    name: str,  #187 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_6]  #188 (line in Coconut source)
    ) -> CaptureOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_6],]), (_coconut.typing.Tuple[_coconut_typevar_A_6,])]:  #189 (line in Coconut source)
    ...  #185 (line in Coconut source)



def Capture_(mods: Modifiers, name: str, tp: T.Any) -> T.Any:  #192 (line in Coconut source)
    """
    data Capture' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    -- Capture_([Lenient], "id", int) is an Either, for a handler that wants to
    --  know about the ones that can't be parsed (which no other route gets)
    """  #197 (line in Coconut source)
    return CaptureOf(mods, name, tp)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture_)  #192 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #201 (line in Coconut source)
if TYPE_CHECKING:  #201 (line in Coconut source)
    class _coconut_data_fields_CaptureAll(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_7]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #201 (line in Coconut source)
        __match_args__ = ('captureName', 'captureType')  #201 (line in Coconut source)
        def __new__(cls,  #201 (line in Coconut source)
            captureName: 'str',  #202 (line in Coconut source)
            captureType: 'TypeForm[_coconut_typevar_A_7]'):  #203 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #201 (line in Coconut source)
        @_coconut.property  #201 (line in Coconut source)
        def captureName(self) -> 'str':  #201 (line in Coconut source)
            raise _coconut.NotImplementedError()  #201 (line in Coconut source)
        @_coconut.property  #201 (line in Coconut source)
        def captureType(self) -> 'TypeForm[_coconut_typevar_A_7]':  #201 (line in Coconut source)
            raise _coconut.NotImplementedError()  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    class _coconut_data_fields_CaptureAll(_coconut.NamedTuple("CaptureAll", [("captureName", 'str'), ("captureType", 'TypeForm[_coconut_typevar_A_7]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #201 (line in Coconut source)
        __slots__ = ()  #201 (line in Coconut source)
class CaptureAll(_coconut_data_fields_CaptureAll[_coconut_typevar_A_7],  #201 (line in Coconut source)
    Combinator[T.Tuple[T.Sequence[_coconut_typevar_A_7]], T.Tuple[T.Sequence[_coconut_typevar_A_7]]], _coconut.typing.Generic[_coconut_typevar_A_7]):  #204 (line in Coconut source)
    """
    data CaptureAll (sym :: Symbol) (a :: Type)
    -- all of the rest of the path
    """  #208 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('captureName', 'captureType')  #201 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #201 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #201 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        captureName: str  #201 (line in Coconut source)
        captureType: TypeForm[_coconut_typevar_A_7]  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captureName, captureType,) = _coconut.data_field_getters(2)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)
    linkArgs = 1  #209 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captureName', 'captureType'))  #209 (line in Coconut source)

_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #212 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #212 (line in Coconut source)
if TYPE_CHECKING:  #212 (line in Coconut source)
    class _coconut_data_fields_QueryParamOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #212 (line in Coconut source)
        __match_args__ = ('mods', 'paramName', 'paramType')  #212 (line in Coconut source)
        def __new__(cls,  #212 (line in Coconut source)
            mods: 'Modifiers',  #213 (line in Coconut source)
            paramName: 'str',  #214 (line in Coconut source)
            paramType: 'T.Any') -> 'QueryParamOf[_coconut.typing.Any, _coconut.typing.Any]':  #215 (line in Coconut source)
            raise _coconut.NotImplementedError()  #212 (line in Coconut source)
        @_coconut.property  #212 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #212 (line in Coconut source)
            raise _coconut.NotImplementedError()  #212 (line in Coconut source)
        @_coconut.property  #212 (line in Coconut source)
        def paramName(self) -> 'str':  #212 (line in Coconut source)
            raise _coconut.NotImplementedError()  #212 (line in Coconut source)
        @_coconut.property  #212 (line in Coconut source)
        def paramType(self) -> 'T.Any':  #212 (line in Coconut source)
            raise _coconut.NotImplementedError()  #212 (line in Coconut source)
else:  #212 (line in Coconut source)
    class _coconut_data_fields_QueryParamOf(_coconut.NamedTuple("QueryParamOf", [("mods", 'Modifiers'), ("paramName", 'str'), ("paramType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #212 (line in Coconut source)
        __slots__ = ()  #212 (line in Coconut source)
class QueryParamOf(_coconut_data_fields_QueryParamOf[_coconut_typevar_S_6, _coconut_typevar_C_6],  #212 (line in Coconut source)
    Combinator[_coconut_typevar_S_6, _coconut_typevar_C_6], _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #216 (line in Coconut source)
    """
    data QueryParam' mods sym a
    -- what a QueryParam is
    """  #220 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ('mods', 'paramName', 'paramType')  #212 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #212 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #212 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        mods: Modifiers  #212 (line in Coconut source)
        paramName: str  #212 (line in Coconut source)
        paramType: T.Any  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, paramName, paramType,) = _coconut.data_field_getters(3)  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)
    linkArgs = 1  #221 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'paramName', 'paramType'))  #221 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #224 (line in Coconut source)

def QueryParam(name: str, tp: TypeForm[_coconut_typevar_A_8]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_8],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_8],])]:  #224 (line in Coconut source)
    """
    type QueryParam = QueryParam' '[Optional, Strict]
    -- ?name=value, or nothing if it isn't there
    """  #228 (line in Coconut source)
    return QueryParamOf([Optional, Strict], name, tp)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam)  #224 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #233 (line in Coconut source)

@T.overload  #232 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], Description])], name: str, tp: TypeForm[_coconut_typevar_A_9]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_9],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_9],])]:  # pyright: ignore[reportOverlappingOverload]  #233 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #233 (line in Coconut source)



_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #237 (line in Coconut source)

@T.overload  #236 (line in Coconut source)
def QueryParam_(  #237 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], Description])],  #238 (line in Coconut source)
    name: str,  #239 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_10]  #240 (line in Coconut source)
    ) -> QueryParamOf[(_coconut.typing.Tuple[_coconut_typevar_A_10,]), (_coconut.typing.Tuple[_coconut_typevar_A_10,])]:  #241 (line in Coconut source)
    ...  #237 (line in Coconut source)



_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #245 (line in Coconut source)

@T.overload  #244 (line in Coconut source)
def QueryParam_(  #245 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], T.Type[Lenient], Description])],  #246 (line in Coconut source)
    name: str,  #247 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11]  #248 (line in Coconut source)
    ) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[Either[str, _coconut_typevar_A_11]],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_11],])]:  #249 (line in Coconut source)
    ...  #245 (line in Coconut source)



_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #253 (line in Coconut source)

@T.overload  #252 (line in Coconut source)
def QueryParam_(  #253 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], T.Type[Lenient], Description])],  #254 (line in Coconut source)
    name: str,  #255 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_12]  #256 (line in Coconut source)
    ) -> QueryParamOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_12],]), (_coconut.typing.Tuple[_coconut_typevar_A_12,])]:  #257 (line in Coconut source)
    ...  #253 (line in Coconut source)



def QueryParam_(mods: T.Any, name: str, tp: T.Any) -> T.Any:  #260 (line in Coconut source)
    """
    data QueryParam' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    -- QueryParam_([Required], "page", int) is an int (see Servant.API.Modifiers)
    """  #264 (line in Coconut source)
    return QueryParamOf(mods, name, tp)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #260 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #268 (line in Coconut source)
if TYPE_CHECKING:  #268 (line in Coconut source)
    class _coconut_data_fields_QueryParams(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_13]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_13]):  #268 (line in Coconut source)
        __match_args__ = ('paramName', 'paramType')  #268 (line in Coconut source)
        def __new__(cls,  #268 (line in Coconut source)
            paramName: 'str',  #269 (line in Coconut source)
            paramType: 'TypeForm[_coconut_typevar_A_13]'):  #270 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #268 (line in Coconut source)
        @_coconut.property  #268 (line in Coconut source)
        def paramName(self) -> 'str':  #268 (line in Coconut source)
            raise _coconut.NotImplementedError()  #268 (line in Coconut source)
        @_coconut.property  #268 (line in Coconut source)
        def paramType(self) -> 'TypeForm[_coconut_typevar_A_13]':  #268 (line in Coconut source)
            raise _coconut.NotImplementedError()  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    class _coconut_data_fields_QueryParams(_coconut.NamedTuple("QueryParams", [("paramName", 'str'), ("paramType", 'TypeForm[_coconut_typevar_A_13]')]), _coconut.typing.Generic[_coconut_typevar_A_13]):  #268 (line in Coconut source)
        __slots__ = ()  #268 (line in Coconut source)
class QueryParams(_coconut_data_fields_QueryParams[_coconut_typevar_A_13],  #268 (line in Coconut source)
    Combinator[T.Tuple[T.Sequence[_coconut_typevar_A_13]], T.Tuple[T.Sequence[_coconut_typevar_A_13]]], _coconut.typing.Generic[_coconut_typevar_A_13]):  #271 (line in Coconut source)
    """
    data QueryParams (sym :: Symbol) (a :: Type)
    -- all of ?name=value&name=value (or name[]=value)
    """  #275 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ('paramName', 'paramType')  #268 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #268 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #268 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        paramName: str  #268 (line in Coconut source)
        paramType: TypeForm[_coconut_typevar_A_13]  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName, paramType,) = _coconut.data_field_getters(2)  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)
    linkArgs = 1  #276 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName', 'paramType'))  #276 (line in Coconut source)

class QueryFlag(_coconut.NamedTuple("QueryFlag", [("paramName", 'str')]), Combinator[T.Tuple[bool], T.Tuple[bool]]):  #279 (line in Coconut source)
    """
    data QueryFlag (sym :: Symbol)
    -- whether there's a ?name (without a value, or with "true" or "1")
    """  #283 (line in Coconut source)
    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ('paramName',)  #279 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #279 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #279 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        paramName: str  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName,) = _coconut.data_field_getters(1)  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)
    linkArgs = 1  #284 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName',))  #284 (line in Coconut source)

class QueryString(_coconut.collections.namedtuple("QueryString", ()), Combinator[T.Tuple[Query], T.Tuple[Query]]):  #287 (line in Coconut source)
    """
    data QueryString
    -- all of the query string, whatever is in it
    """  #291 (line in Coconut source)


    __slots__ = ()  #287 (line in Coconut source)
    _coconut_is_data = True  #287 (line in Coconut source)
    __match_args__ = ()  #287 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #287 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #287 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #287 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #287 (line in Coconut source)
    def __eq__(self, other):  #287 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #287 (line in Coconut source)
    def __hash__(self):  #287 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #287 (line in Coconut source)
    if not TYPE_CHECKING:  #287 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #287 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #287 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #287 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #287 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #287 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #287 (line in Coconut source)

_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #294 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #294 (line in Coconut source)
if TYPE_CHECKING:  #294 (line in Coconut source)
    class _coconut_data_fields_HeaderOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #294 (line in Coconut source)
        __match_args__ = ('mods', 'headerName', 'headerType')  #294 (line in Coconut source)
        def __new__(cls,  #294 (line in Coconut source)
            mods: 'Modifiers',  #295 (line in Coconut source)
            headerName: 'str',  #296 (line in Coconut source)
            headerType: 'T.Any') -> 'HeaderOf[_coconut.typing.Any, _coconut.typing.Any]':  #297 (line in Coconut source)
            raise _coconut.NotImplementedError()  #294 (line in Coconut source)
        @_coconut.property  #294 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #294 (line in Coconut source)
            raise _coconut.NotImplementedError()  #294 (line in Coconut source)
        @_coconut.property  #294 (line in Coconut source)
        def headerName(self) -> 'str':  #294 (line in Coconut source)
            raise _coconut.NotImplementedError()  #294 (line in Coconut source)
        @_coconut.property  #294 (line in Coconut source)
        def headerType(self) -> 'T.Any':  #294 (line in Coconut source)
            raise _coconut.NotImplementedError()  #294 (line in Coconut source)
else:  #294 (line in Coconut source)
    class _coconut_data_fields_HeaderOf(_coconut.NamedTuple("HeaderOf", [("mods", 'Modifiers'), ("headerName", 'str'), ("headerType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #294 (line in Coconut source)
        __slots__ = ()  #294 (line in Coconut source)
class HeaderOf(_coconut_data_fields_HeaderOf[_coconut_typevar_S_7, _coconut_typevar_C_7],  #294 (line in Coconut source)
    Combinator[_coconut_typevar_S_7, _coconut_typevar_C_7], _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #298 (line in Coconut source)
    """
    data Header' mods sym a
    -- what a Header is
    """  #302 (line in Coconut source)


    __slots__ = ()  #294 (line in Coconut source)
    _coconut_is_data = True  #294 (line in Coconut source)
    __match_args__ = ('mods', 'headerName', 'headerType')  #294 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #294 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #294 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #294 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #294 (line in Coconut source)
    def __eq__(self, other):  #294 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #294 (line in Coconut source)
    def __hash__(self):  #294 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #294 (line in Coconut source)
    if not TYPE_CHECKING:  #294 (line in Coconut source)
        mods: Modifiers  #294 (line in Coconut source)
        headerName: str  #294 (line in Coconut source)
        headerType: T.Any  #294 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #294 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #294 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #294 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #294 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #294 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, headerName, headerType,) = _coconut.data_field_getters(3)  #294 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #294 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'headerName', 'headerType'))  #294 (line in Coconut source)

_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #305 (line in Coconut source)

def Header(name: str, tp: TypeForm[_coconut_typevar_A_14]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_14],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_14],])]:  #305 (line in Coconut source)
    """
    type Header = Header' '[Optional, Strict]
    -- a header of the request, or nothing if it isn't there
    """  #309 (line in Coconut source)
    return HeaderOf([Optional, Strict], name, tp)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header)  #305 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #314 (line in Coconut source)

@T.overload  #313 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], Description])], name: str, tp: TypeForm[_coconut_typevar_A_15]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_15],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_15],])]:  # pyright: ignore[reportOverlappingOverload]  #314 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #314 (line in Coconut source)



_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #318 (line in Coconut source)

@T.overload  #317 (line in Coconut source)
def Header_(  #318 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], Description])],  #319 (line in Coconut source)
    name: str,  #320 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_16]  #321 (line in Coconut source)
    ) -> HeaderOf[(_coconut.typing.Tuple[_coconut_typevar_A_16,]), (_coconut.typing.Tuple[_coconut_typevar_A_16,])]:  #322 (line in Coconut source)
    ...  #318 (line in Coconut source)



_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #326 (line in Coconut source)

@T.overload  #325 (line in Coconut source)
def Header_(  #326 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], T.Type[Lenient], Description])],  #327 (line in Coconut source)
    name: str,  #328 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_17]  #329 (line in Coconut source)
    ) -> HeaderOf[(_coconut.typing.Tuple[Maybe[Either[str, _coconut_typevar_A_17]],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_17],])]:  #330 (line in Coconut source)
    ...  #326 (line in Coconut source)



_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #334 (line in Coconut source)

@T.overload  #333 (line in Coconut source)
def Header_(  #334 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], T.Type[Lenient], Description])],  #335 (line in Coconut source)
    name: str,  #336 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_18]  #337 (line in Coconut source)
    ) -> HeaderOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_18],]), (_coconut.typing.Tuple[_coconut_typevar_A_18,])]:  #338 (line in Coconut source)
    ...  #334 (line in Coconut source)



def Header_(mods: T.Any, name: str, tp: T.Any) -> T.Any:  #341 (line in Coconut source)
    """
    data Header' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    """  #344 (line in Coconut source)
    return HeaderOf(mods, name, tp)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #341 (line in Coconut source)


class Host(_coconut.NamedTuple("Host", [("hostName", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #348 (line in Coconut source)
    """
    data Host (sym :: Symbol)
    -- only for requests to this host
    """  #352 (line in Coconut source)
    __slots__ = ()  #348 (line in Coconut source)
    _coconut_is_data = True  #348 (line in Coconut source)
    __match_args__ = ('hostName',)  #348 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #348 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #348 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #348 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #348 (line in Coconut source)
    def __eq__(self, other):  #348 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #348 (line in Coconut source)
    def __hash__(self):  #348 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #348 (line in Coconut source)
    if not TYPE_CHECKING:  #348 (line in Coconut source)
        hostName: str  #348 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #348 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #348 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #348 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #348 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #348 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hostName,) = _coconut.data_field_getters(1)  #348 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #348 (line in Coconut source)
    serverArgs = 0  #353 (line in Coconut source)
    clientArgs = 0  #354 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hostName',))  #354 (line in Coconut source)

_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #357 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #357 (line in Coconut source)
if TYPE_CHECKING:  #357 (line in Coconut source)
    class _coconut_data_fields_ReqBodyOf(_coconut.typing.Tuple['Modifiers', 'ContentTypes', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #357 (line in Coconut source)
        __match_args__ = ('mods', 'contentTypes', 'bodyType')  #357 (line in Coconut source)
        def __new__(cls,  #357 (line in Coconut source)
            mods: 'Modifiers',  #358 (line in Coconut source)
            contentTypes: 'ContentTypes',  #359 (line in Coconut source)
            bodyType: 'T.Any') -> 'ReqBodyOf[_coconut.typing.Any, _coconut.typing.Any]':  #360 (line in Coconut source)
            raise _coconut.NotImplementedError()  #357 (line in Coconut source)
        @_coconut.property  #357 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #357 (line in Coconut source)
            raise _coconut.NotImplementedError()  #357 (line in Coconut source)
        @_coconut.property  #357 (line in Coconut source)
        def contentTypes(self) -> 'ContentTypes':  #357 (line in Coconut source)
            raise _coconut.NotImplementedError()  #357 (line in Coconut source)
        @_coconut.property  #357 (line in Coconut source)
        def bodyType(self) -> 'T.Any':  #357 (line in Coconut source)
            raise _coconut.NotImplementedError()  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    class _coconut_data_fields_ReqBodyOf(_coconut.NamedTuple("ReqBodyOf", [("mods", 'Modifiers'), ("contentTypes", 'ContentTypes'), ("bodyType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #357 (line in Coconut source)
        __slots__ = ()  #357 (line in Coconut source)
class ReqBodyOf(_coconut_data_fields_ReqBodyOf[_coconut_typevar_S_8, _coconut_typevar_C_8],  #357 (line in Coconut source)
    Combinator[_coconut_typevar_S_8, _coconut_typevar_C_8], _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #361 (line in Coconut source)
    """
    data ReqBody' mods contentTypes a
    -- what a ReqBody is
    """  #365 (line in Coconut source)


    __slots__ = ()  #357 (line in Coconut source)
    _coconut_is_data = True  #357 (line in Coconut source)
    __match_args__ = ('mods', 'contentTypes', 'bodyType')  #357 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #357 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #357 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #357 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #357 (line in Coconut source)
    def __eq__(self, other):  #357 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #357 (line in Coconut source)
    def __hash__(self):  #357 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #357 (line in Coconut source)
    if not TYPE_CHECKING:  #357 (line in Coconut source)
        mods: Modifiers  #357 (line in Coconut source)
        contentTypes: ContentTypes  #357 (line in Coconut source)
        bodyType: T.Any  #357 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #357 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #357 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #357 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #357 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #357 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, contentTypes, bodyType,) = _coconut.data_field_getters(3)  #357 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #357 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'contentTypes', 'bodyType'))  #357 (line in Coconut source)

if TYPE_CHECKING:  #368 (line in Coconut source)
    _coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #368 (line in Coconut source)
    def ReqBody(ctypes: ContentTypes, tp: TypeForm[_coconut_typevar_A_19]) -> ReqBodyOf[(_coconut.typing.Tuple[_coconut_typevar_A_19,]), (_coconut.typing.Tuple[_coconut_typevar_A_19,])]:  #368 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #368 (line in Coconut source)

        return ReqBodyOf([Required, Strict], ctypes, tp)  #374 (line in Coconut source)


else:  #368 (line in Coconut source)
    @_coconut_match_params('0 ctypes, tp', {"ctypes": 'ContentTypes'})  #368 (line in Coconut source)
    def ReqBody(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #368 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #368 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #368 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #368 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #368 (line in Coconut source)
        if not _coconut_match_check_1:  #374 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #374 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctypes")  #374 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #374 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_match_temp_4  #374 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #374 (line in Coconut source)
                if not _coconut_match_kwargs:  #374 (line in Coconut source)
                    _coconut_match_check_1 = True  #374 (line in Coconut source)
            if _coconut_match_check_1:  #374 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #374 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #374 (line in Coconut source)

                return ReqBodyOf([Required, Strict], ctypes, tp)  #374 (line in Coconut source)



        if _coconut_match_check_1 is False:  #368 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ReqBody[A]', _coconut_match_args, _coconut_match_kwargs)  #368 (line in Coconut source)




_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #378 (line in Coconut source)

@T.overload  #377 (line in Coconut source)
def ReqBody_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Strict], T.Type[Required], Description])], ctypes: ContentTypes, tp: TypeForm[_coconut_typevar_A_20]) -> ReqBodyOf[(_coconut.typing.Tuple[_coconut_typevar_A_20,]), (_coconut.typing.Tuple[_coconut_typevar_A_20,])]:  # pyright: ignore[reportOverlappingOverload]  #378 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #378 (line in Coconut source)



_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #382 (line in Coconut source)

@T.overload  #381 (line in Coconut source)
def ReqBody_(  #382 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Lenient], T.Type[Required], Description])],  #383 (line in Coconut source)
    ctypes: ContentTypes,  #384 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_21]  #385 (line in Coconut source)
    ) -> ReqBodyOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_21],]), (_coconut.typing.Tuple[_coconut_typevar_A_21,])]:  #386 (line in Coconut source)
    ...  #382 (line in Coconut source)



def ReqBody_(mods: Modifiers, ctypes: ContentTypes, tp: T.Any) -> T.Any:  #389 (line in Coconut source)
    """
    data ReqBody' (mods :: [Type]) (contentTypes :: [Type]) (a :: Type)
    -- ReqBody_([Lenient], [JSON], User) is an Either, for a handler that wants
    --  to know about the ones that can't be parsed
    """  #394 (line in Coconut source)
    return ReqBodyOf(mods, ctypes, tp)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ReqBody_)  #389 (line in Coconut source)


class RemoteHost(_coconut.collections.namedtuple("RemoteHost", ()), Combinator[T.Tuple[SockAddr], T.Tuple[()]]):  #398 (line in Coconut source)
    """
    data RemoteHost
    -- gives the handler the address that the request is from
    """  #402 (line in Coconut source)
    __slots__ = ()  #398 (line in Coconut source)
    _coconut_is_data = True  #398 (line in Coconut source)
    __match_args__ = ()  #398 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #398 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #398 (line in Coconut source)
    def __eq__(self, other):  #398 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #398 (line in Coconut source)
    def __hash__(self):  #398 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #398 (line in Coconut source)
    if not TYPE_CHECKING:  #398 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #398 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #398 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #398 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #398 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #398 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #398 (line in Coconut source)
    clientArgs = 0  #403 (line in Coconut source)


class IsSecure(_coconut.collections.namedtuple("IsSecure", ()), Combinator[T.Tuple[bool], T.Tuple[()]]):  #406 (line in Coconut source)
    """
    data IsSecure = Secure | NotSecure
    -- gives the handler whether the request came over HTTPS
    """  #410 (line in Coconut source)
    __slots__ = ()  #406 (line in Coconut source)
    _coconut_is_data = True  #406 (line in Coconut source)
    __match_args__ = ()  #406 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #406 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #406 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #406 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #406 (line in Coconut source)
    def __eq__(self, other):  #406 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #406 (line in Coconut source)
    def __hash__(self):  #406 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #406 (line in Coconut source)
    if not TYPE_CHECKING:  #406 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #406 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #406 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #406 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #406 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #406 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #406 (line in Coconut source)
    clientArgs = 0  #411 (line in Coconut source)


class HttpVersion(_coconut.collections.namedtuple("HttpVersion", ()), Combinator[T.Tuple[_HttpVersion], T.Tuple[()]]):  #414 (line in Coconut source)
    """
    data HttpVersion = HttpVersion {httpMajor :: Int, httpMinor :: Int}
    -- gives the handler the request's version of HTTP
    """  #418 (line in Coconut source)
    __slots__ = ()  #414 (line in Coconut source)
    _coconut_is_data = True  #414 (line in Coconut source)
    __match_args__ = ()  #414 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #414 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #414 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #414 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #414 (line in Coconut source)
    def __eq__(self, other):  #414 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #414 (line in Coconut source)
    def __hash__(self):  #414 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #414 (line in Coconut source)
    if not TYPE_CHECKING:  #414 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #414 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #414 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #414 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #414 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #414 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #414 (line in Coconut source)
    clientArgs = 0  #419 (line in Coconut source)


class Vault(_coconut.collections.namedtuple("Vault", ()), Combinator[T.Tuple[_Vault.Vault], T.Tuple[()]]):  #422 (line in Coconut source)
    """
    type Vault = Vault RealWorld
    -- gives the handler what middleware has put in the request's vault
    """  #426 (line in Coconut source)
    __slots__ = ()  #422 (line in Coconut source)
    _coconut_is_data = True  #422 (line in Coconut source)
    __match_args__ = ()  #422 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #422 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #422 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #422 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #422 (line in Coconut source)
    def __eq__(self, other):  #422 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #422 (line in Coconut source)
    def __hash__(self):  #422 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #422 (line in Coconut source)
    if not TYPE_CHECKING:  #422 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #422 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #422 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #422 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #422 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #422 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #422 (line in Coconut source)
    clientArgs = 0  #427 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #430 (line in Coconut source)
if TYPE_CHECKING:  #430 (line in Coconut source)
    class _coconut_data_fields_WithResource(_coconut.typing.Tuple['TypeForm[_coconut_typevar_A_22]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_22]):  #430 (line in Coconut source)
        __match_args__ = ('resourceType',)  #430 (line in Coconut source)
        def __new__(cls, resourceType: 'TypeForm[_coconut_typevar_A_22]'):  #430 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #430 (line in Coconut source)
        @_coconut.property  #430 (line in Coconut source)
        def resourceType(self) -> 'TypeForm[_coconut_typevar_A_22]':  #430 (line in Coconut source)
            raise _coconut.NotImplementedError()  #430 (line in Coconut source)
else:  #430 (line in Coconut source)
    class _coconut_data_fields_WithResource(_coconut.NamedTuple("WithResource", [("resourceType", 'TypeForm[_coconut_typevar_A_22]')]), _coconut.typing.Generic[_coconut_typevar_A_22]):  #430 (line in Coconut source)
        __slots__ = ()  #430 (line in Coconut source)
class WithResource(_coconut_data_fields_WithResource[_coconut_typevar_A_22], Combinator[T.Tuple[_coconut_typevar_A_22], T.Tuple[()]], _coconut.typing.Generic[_coconut_typevar_A_22]):  #430 (line in Coconut source)
    """
    data WithResource res
    -- gives the handler something from the Acquire in the context (see
    --  Resource, in Servant.Server), which is freed once it's done
    """  #435 (line in Coconut source)
    __slots__ = ()  #430 (line in Coconut source)
    _coconut_is_data = True  #430 (line in Coconut source)
    __match_args__ = ('resourceType',)  #430 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #430 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #430 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #430 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #430 (line in Coconut source)
    def __eq__(self, other):  #430 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #430 (line in Coconut source)
    def __hash__(self):  #430 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #430 (line in Coconut source)
    if not TYPE_CHECKING:  #430 (line in Coconut source)
        resourceType: TypeForm[_coconut_typevar_A_22]  #430 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #430 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #430 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #430 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #430 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #430 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resourceType,) = _coconut.data_field_getters(1)  #430 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #430 (line in Coconut source)
    clientArgs = 0  #436 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resourceType',))  #436 (line in Coconut source)

class Summary(_coconut.NamedTuple("Summary", [("description", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #439 (line in Coconut source)
    """
    data Summary (sym :: Symbol)
    -- a few words on what a route is for
    """  #443 (line in Coconut source)
    __slots__ = ()  #439 (line in Coconut source)
    _coconut_is_data = True  #439 (line in Coconut source)
    __match_args__ = ('description',)  #439 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #439 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #439 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #439 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #439 (line in Coconut source)
    def __eq__(self, other):  #439 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #439 (line in Coconut source)
    def __hash__(self):  #439 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #439 (line in Coconut source)
    if not TYPE_CHECKING:  #439 (line in Coconut source)
        description: str  #439 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #439 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #439 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #439 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #439 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #439 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (description,) = _coconut.data_field_getters(1)  #439 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #439 (line in Coconut source)
    serverArgs = 0  #444 (line in Coconut source)
    clientArgs = 0  #445 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('description',))  #445 (line in Coconut source)

class Description(_coconut.NamedTuple("Description", [("description", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]], Modifier):  #448 (line in Coconut source)
    """
    data Description (sym :: Symbol)
    -- more words on what a route is for, or, as one of its modifiers, on what an
    --  argument is: Capture_([Description("Which user")], "id", int)
    """  #453 (line in Coconut source)
    __slots__ = ()  #448 (line in Coconut source)
    _coconut_is_data = True  #448 (line in Coconut source)
    __match_args__ = ('description',)  #448 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #448 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #448 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #448 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #448 (line in Coconut source)
    def __eq__(self, other):  #448 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #448 (line in Coconut source)
    def __hash__(self):  #448 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #448 (line in Coconut source)
    if not TYPE_CHECKING:  #448 (line in Coconut source)
        description: str  #448 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #448 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #448 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #448 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #448 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #448 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (description,) = _coconut.data_field_getters(1)  #448 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #448 (line in Coconut source)
    serverArgs = 0  #454 (line in Coconut source)
    clientArgs = 0  #455 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('description',))  #455 (line in Coconut source)

class OperationId(_coconut.NamedTuple("OperationId", [("operationId", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #458 (line in Coconut source)
    """
    data OperationId (sym :: Symbol)
    -- a name for a route, which programs that are made from a description of
    --  the API call it
    """  #463 (line in Coconut source)
    __slots__ = ()  #458 (line in Coconut source)
    _coconut_is_data = True  #458 (line in Coconut source)
    __match_args__ = ('operationId',)  #458 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #458 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #458 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #458 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #458 (line in Coconut source)
    def __eq__(self, other):  #458 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #458 (line in Coconut source)
    def __hash__(self):  #458 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #458 (line in Coconut source)
    if not TYPE_CHECKING:  #458 (line in Coconut source)
        operationId: str  #458 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #458 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #458 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #458 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #458 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #458 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (operationId,) = _coconut.data_field_getters(1)  #458 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #458 (line in Coconut source)
    serverArgs = 0  #464 (line in Coconut source)
    clientArgs = 0  #465 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('operationId',))  #465 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #468 (line in Coconut source)
if TYPE_CHECKING:  #468 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.typing.Tuple['TypeForm[_coconut_typevar_A_23]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #468 (line in Coconut source)
        __match_args__ = ('fragmentType',)  #468 (line in Coconut source)
        def __new__(cls, fragmentType: 'TypeForm[_coconut_typevar_A_23]'):  #468 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #468 (line in Coconut source)
        @_coconut.property  #468 (line in Coconut source)
        def fragmentType(self) -> 'TypeForm[_coconut_typevar_A_23]':  #468 (line in Coconut source)
            raise _coconut.NotImplementedError()  #468 (line in Coconut source)
else:  #468 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.NamedTuple("Fragment", [("fragmentType", 'TypeForm[_coconut_typevar_A_23]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #468 (line in Coconut source)
        __slots__ = ()  #468 (line in Coconut source)
class Fragment(_coconut_data_fields_Fragment[_coconut_typevar_A_23], Combinator[T.Tuple[()], T.Tuple[()]], _coconut.typing.Generic[_coconut_typevar_A_23]):  #468 (line in Coconut source)
    """
    data Fragment (a :: Type)
    -- what comes after the # in a link. (Browsers don't send it, so it's only
    --  an argument in Servant.Links.)
    """  #473 (line in Coconut source)
    __slots__ = ()  #468 (line in Coconut source)
    _coconut_is_data = True  #468 (line in Coconut source)
    __match_args__ = ('fragmentType',)  #468 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #468 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #468 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #468 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #468 (line in Coconut source)
    def __eq__(self, other):  #468 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #468 (line in Coconut source)
    def __hash__(self):  #468 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #468 (line in Coconut source)
    if not TYPE_CHECKING:  #468 (line in Coconut source)
        fragmentType: TypeForm[_coconut_typevar_A_23]  #468 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #468 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #468 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #468 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #468 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #468 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fragmentType,) = _coconut.data_field_getters(1)  #468 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #468 (line in Coconut source)
    serverArgs = 0  #474 (line in Coconut source)
    clientArgs = 0  #475 (line in Coconut source)
    linkArgs = 1  #476 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fragmentType',))  #476 (line in Coconut source)

class WithNamedContext(_coconut.NamedTuple("WithNamedContext", [("contextName", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #479 (line in Coconut source)
    """
    data WithNamedContext (name :: Symbol) (subContext :: [Type]) subApi
    -- WithNamedContext("admin") / api uses what's in the context's
    --  NamedContext("admin", ...) for the API
    """  #484 (line in Coconut source)
    __slots__ = ()  #479 (line in Coconut source)
    _coconut_is_data = True  #479 (line in Coconut source)
    __match_args__ = ('contextName',)  #479 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #479 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #479 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #479 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #479 (line in Coconut source)
    def __eq__(self, other):  #479 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #479 (line in Coconut source)
    def __hash__(self):  #479 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #479 (line in Coconut source)
    if not TYPE_CHECKING:  #479 (line in Coconut source)
        contextName: str  #479 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #479 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #479 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #479 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #479 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #479 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contextName,) = _coconut.data_field_getters(1)  #479 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #479 (line in Coconut source)
    serverArgs = 0  #485 (line in Coconut source)
    clientArgs = 0  #486 (line in Coconut source)


    # Authentication:


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contextName',))  #486 (line in Coconut source)

class BasicAuthData(_coconut.NamedTuple("BasicAuthData", [("basicAuthUsername", 'bytes'), ("basicAuthPassword", 'bytes')])):  #492 (line in Coconut source)
    """
    data BasicAuthData = BasicAuthData {basicAuthUsername :: ByteString, basicAuthPassword :: ByteString}
    """  #495 (line in Coconut source)

    __slots__ = ()  #492 (line in Coconut source)
    _coconut_is_data = True  #492 (line in Coconut source)
    __match_args__ = ('basicAuthUsername', 'basicAuthPassword')  #492 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #492 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #492 (line in Coconut source)
    def __eq__(self, other):  #492 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #492 (line in Coconut source)
    def __hash__(self):  #492 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #492 (line in Coconut source)
    if not TYPE_CHECKING:  #492 (line in Coconut source)
        basicAuthUsername: bytes  #492 (line in Coconut source)
        basicAuthPassword: bytes  #492 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #492 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #492 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #492 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #492 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (basicAuthUsername, basicAuthPassword,) = _coconut.data_field_getters(2)  #492 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #492 (line in Coconut source)

    def __repr__(self) -> str:  #497 (line in Coconut source)
        return f"BasicAuthData({self.basicAuthUsername!r}, <REDACTED>)"  #497 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('basicAuthUsername', 'basicAuthPassword'))  #497 (line in Coconut source)

_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #500 (line in Coconut source)
if TYPE_CHECKING:  #500 (line in Coconut source)
    class _coconut_data_fields_BasicAuth(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_24]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_24]):  #500 (line in Coconut source)
        __match_args__ = ('realm', 'userType')  #500 (line in Coconut source)
        def __new__(cls,  #500 (line in Coconut source)
            realm: 'str',  #501 (line in Coconut source)
            userType: 'TypeForm[_coconut_typevar_A_24]'):  #502 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #500 (line in Coconut source)
        @_coconut.property  #500 (line in Coconut source)
        def realm(self) -> 'str':  #500 (line in Coconut source)
            raise _coconut.NotImplementedError()  #500 (line in Coconut source)
        @_coconut.property  #500 (line in Coconut source)
        def userType(self) -> 'TypeForm[_coconut_typevar_A_24]':  #500 (line in Coconut source)
            raise _coconut.NotImplementedError()  #500 (line in Coconut source)
else:  #500 (line in Coconut source)
    class _coconut_data_fields_BasicAuth(_coconut.NamedTuple("BasicAuth", [("realm", 'str'), ("userType", 'TypeForm[_coconut_typevar_A_24]')]), _coconut.typing.Generic[_coconut_typevar_A_24]):  #500 (line in Coconut source)
        __slots__ = ()  #500 (line in Coconut source)
class BasicAuth(_coconut_data_fields_BasicAuth[_coconut_typevar_A_24],  #500 (line in Coconut source)
    Combinator[T.Tuple[_coconut_typevar_A_24], T.Tuple[BasicAuthData]], _coconut.typing.Generic[_coconut_typevar_A_24]):  #503 (line in Coconut source)
    """
    data BasicAuth (realm :: Symbol) (userData :: Type)
    -- a name and password, that a BasicAuthCheck in the context turns into a
    --  user. A client has a BasicAuthData as its argument.
    """  #508 (line in Coconut source)


    __slots__ = ()  #500 (line in Coconut source)
    _coconut_is_data = True  #500 (line in Coconut source)
    __match_args__ = ('realm', 'userType')  #500 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #500 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #500 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #500 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #500 (line in Coconut source)
    def __eq__(self, other):  #500 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #500 (line in Coconut source)
    def __hash__(self):  #500 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #500 (line in Coconut source)
    if not TYPE_CHECKING:  #500 (line in Coconut source)
        realm: str  #500 (line in Coconut source)
        userType: TypeForm[_coconut_typevar_A_24]  #500 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #500 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #500 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #500 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #500 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #500 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (realm, userType,) = _coconut.data_field_getters(2)  #500 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #500 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('realm', 'userType'))  #500 (line in Coconut source)

_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #511 (line in Coconut source)
if TYPE_CHECKING:  #511 (line in Coconut source)
    class _coconut_data_fields_AuthenticatedRequest(_coconut.typing.Tuple['_coconut_typevar_A_25', '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_25]):  #511 (line in Coconut source)
        __match_args__ = ('authClientData', 'authenticate')  #511 (line in Coconut source)
        def __new__(cls, authClientData: '_coconut_typevar_A_25', authenticate: '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]'):  #511 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #511 (line in Coconut source)
        @_coconut.property  #511 (line in Coconut source)
        def authClientData(self) -> '_coconut_typevar_A_25':  #511 (line in Coconut source)
            raise _coconut.NotImplementedError()  #511 (line in Coconut source)
        @_coconut.property  #511 (line in Coconut source)
        def authenticate(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]':  #511 (line in Coconut source)
            raise _coconut.NotImplementedError()  #511 (line in Coconut source)
else:  #511 (line in Coconut source)
    class _coconut_data_fields_AuthenticatedRequest(_coconut.NamedTuple("AuthenticatedRequest", [("authClientData", '_coconut_typevar_A_25'), ("authenticate", '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_25]):  #511 (line in Coconut source)
        __slots__ = ()  #511 (line in Coconut source)
class AuthenticatedRequest(_coconut_data_fields_AuthenticatedRequest[_coconut_typevar_A_25], _coconut.typing.Generic[_coconut_typevar_A_25]):  #511 (line in Coconut source)
    """
    newtype AuthenticatedRequest a = AuthenticatedRequest {unAuthReq :: (AuthClientData a, AuthClientData a -> Request -> Request)}
    -- see mkAuthenticatedRequest
    """  #515 (line in Coconut source)


    __slots__ = ()  #511 (line in Coconut source)
    _coconut_is_data = True  #511 (line in Coconut source)
    __match_args__ = ('authClientData', 'authenticate')  #511 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #511 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #511 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #511 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #511 (line in Coconut source)
    def __eq__(self, other):  #511 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #511 (line in Coconut source)
    def __hash__(self):  #511 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #511 (line in Coconut source)
    if not TYPE_CHECKING:  #511 (line in Coconut source)
        authClientData: _coconut_typevar_A_25  #511 (line in Coconut source)
        authenticate: _coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]  #511 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #511 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #511 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #511 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #511 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #511 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authClientData, authenticate,) = _coconut.data_field_getters(2)  #511 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #511 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authClientData', 'authenticate'))  #511 (line in Coconut source)

_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #518 (line in Coconut source)
if TYPE_CHECKING:  #518 (line in Coconut source)
    class _coconut_data_fields_AuthProtect(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_26]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_26]):  #518 (line in Coconut source)
        __match_args__ = ('tag', 'userType')  #518 (line in Coconut source)
        def __new__(cls,  #518 (line in Coconut source)
            tag: 'str',  #519 (line in Coconut source)
            userType: 'TypeForm[_coconut_typevar_A_26]'):  #520 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #518 (line in Coconut source)
        @_coconut.property  #518 (line in Coconut source)
        def tag(self) -> 'str':  #518 (line in Coconut source)
            raise _coconut.NotImplementedError()  #518 (line in Coconut source)
        @_coconut.property  #518 (line in Coconut source)
        def userType(self) -> 'TypeForm[_coconut_typevar_A_26]':  #518 (line in Coconut source)
            raise _coconut.NotImplementedError()  #518 (line in Coconut source)
else:  #518 (line in Coconut source)
    class _coconut_data_fields_AuthProtect(_coconut.NamedTuple("AuthProtect", [("tag", 'str'), ("userType", 'TypeForm[_coconut_typevar_A_26]')]), _coconut.typing.Generic[_coconut_typevar_A_26]):  #518 (line in Coconut source)
        __slots__ = ()  #518 (line in Coconut source)
class AuthProtect(_coconut_data_fields_AuthProtect[_coconut_typevar_A_26],  #518 (line in Coconut source)
    Combinator[T.Tuple[_coconut_typevar_A_26], T.Tuple[AuthenticatedRequest[T.Any]]], _coconut.typing.Generic[_coconut_typevar_A_26]):  #521 (line in Coconut source)
    """
    data AuthProtect (tag :: k)
    -- any other way to turn a request into a user, by an AuthHandler in the
    --  context. A client has an AuthenticatedRequest as its argument.
    """  #526 (line in Coconut source)


    # Endpoints:


    __slots__ = ()  #518 (line in Coconut source)
    _coconut_is_data = True  #518 (line in Coconut source)
    __match_args__ = ('tag', 'userType')  #518 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #518 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #518 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #518 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #518 (line in Coconut source)
    def __eq__(self, other):  #518 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #518 (line in Coconut source)
    def __hash__(self):  #518 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #518 (line in Coconut source)
    if not TYPE_CHECKING:  #518 (line in Coconut source)
        tag: str  #518 (line in Coconut source)
        userType: TypeForm[_coconut_typevar_A_26]  #518 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #518 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #518 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #518 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #518 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #518 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, userType,) = _coconut.data_field_getters(2)  #518 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #518 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'userType'))  #518 (line in Coconut source)

_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #532 (line in Coconut source)
if TYPE_CHECKING:  #532 (line in Coconut source)
    class _coconut_data_fields_Verb(_coconut.typing.Tuple['StdMethod', 'int', 'ContentTypes', 'TypeForm[_coconut_typevar_A_27]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_27]):  #532 (line in Coconut source)
        __match_args__ = ('method', 'status', 'contentTypes', 'result')  #532 (line in Coconut source)
        def __new__(cls,  #532 (line in Coconut source)
            method: 'StdMethod',  #533 (line in Coconut source)
            status: 'int',  #534 (line in Coconut source)
            contentTypes: 'ContentTypes',  #535 (line in Coconut source)
            result: 'TypeForm[_coconut_typevar_A_27]'):  #536 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #532 (line in Coconut source)
        @_coconut.property  #532 (line in Coconut source)
        def method(self) -> 'StdMethod':  #532 (line in Coconut source)
            raise _coconut.NotImplementedError()  #532 (line in Coconut source)
        @_coconut.property  #532 (line in Coconut source)
        def status(self) -> 'int':  #532 (line in Coconut source)
            raise _coconut.NotImplementedError()  #532 (line in Coconut source)
        @_coconut.property  #532 (line in Coconut source)
        def contentTypes(self) -> 'ContentTypes':  #532 (line in Coconut source)
            raise _coconut.NotImplementedError()  #532 (line in Coconut source)
        @_coconut.property  #532 (line in Coconut source)
        def result(self) -> 'TypeForm[_coconut_typevar_A_27]':  #532 (line in Coconut source)
            raise _coconut.NotImplementedError()  #532 (line in Coconut source)
else:  #532 (line in Coconut source)
    class _coconut_data_fields_Verb(_coconut.NamedTuple("Verb", [("method", 'StdMethod'), ("status", 'int'), ("contentTypes", 'ContentTypes'), ("result", 'TypeForm[_coconut_typevar_A_27]')]), _coconut.typing.Generic[_coconut_typevar_A_27]):  #532 (line in Coconut source)
        __slots__ = ()  #532 (line in Coconut source)
class Verb(_coconut_data_fields_Verb[_coconut_typevar_A_27],  #532 (line in Coconut source)
    Endpoint[_coconut_typevar_A_27], _coconut.typing.Generic[_coconut_typevar_A_27]):  #537 (line in Coconut source)
    """
    data Verb (method :: k1) (statusCode :: Nat) (contentTypes :: [Type]) (a :: Type)
    -- Get([JSON], User) is Verb(GET(), 200, [JSON], User)
    """  #541 (line in Coconut source)


    __slots__ = ()  #532 (line in Coconut source)
    _coconut_is_data = True  #532 (line in Coconut source)
    __match_args__ = ('method', 'status', 'contentTypes', 'result')  #532 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #532 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #532 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #532 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #532 (line in Coconut source)
    def __eq__(self, other):  #532 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #532 (line in Coconut source)
    def __hash__(self):  #532 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #532 (line in Coconut source)
    if not TYPE_CHECKING:  #532 (line in Coconut source)
        method: StdMethod  #532 (line in Coconut source)
        status: int  #532 (line in Coconut source)
        contentTypes: ContentTypes  #532 (line in Coconut source)
        result: TypeForm[_coconut_typevar_A_27]  #532 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #532 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #532 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #532 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #532 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #532 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status, contentTypes, result,) = _coconut.data_field_getters(4)  #532 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #532 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status', 'contentTypes', 'result'))  #532 (line in Coconut source)

_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #550 (line in Coconut source)
class VerbOf(_coconut.NamedTuple("VerbOf", [("method", 'StdMethod'), ("status", 'int')])):  #544 (line in Coconut source)
    """
    What makes a Verb with this method and status: Get([JSON], User). The type
    can be WithHeaders([...], User), and NoContent if there isn't anything.
    """  #548 (line in Coconut source)

    __slots__ = ()  #544 (line in Coconut source)
    _coconut_is_data = True  #544 (line in Coconut source)
    __match_args__ = ('method', 'status')  #544 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #544 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #544 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #544 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #544 (line in Coconut source)
    def __eq__(self, other):  #544 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #544 (line in Coconut source)
    def __hash__(self):  #544 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #544 (line in Coconut source)
    if not TYPE_CHECKING:  #544 (line in Coconut source)
        method: StdMethod  #544 (line in Coconut source)
        status: int  #544 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #544 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #544 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #544 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #544 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #544 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status,) = _coconut.data_field_getters(2)  #544 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #544 (line in Coconut source)

    if TYPE_CHECKING:  #550 (line in Coconut source)
        @_coconut.typing.overload  #550 (line in Coconut source)
        def __call__(self, contentTypes: ContentTypes, result: TypeForm[_coconut_typevar_A_28]) -> Verb[_coconut_typevar_A_28]:  #550 (line in Coconut source)

            # (a type alias isn't a type[A])
            return Verb(  #554 (line in Coconut source)
                self.method, self.status, contentTypes, result)  #555 (line in Coconut source)


        #: type Get = Verb 'GET 200
        @_coconut.typing.overload  #550 (line in Coconut source)
        def __call__(self, contentTypes: ContentTypes, result: T.Any) -> Verb[T.Any]:  #550 (line in Coconut source)

            return Verb(  #554 (line in Coconut source)
                self.method, self.status, contentTypes, result)  #555 (line in Coconut source)



        def __call__(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #550 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #550 (line in Coconut source)
    else:  #550 (line in Coconut source)
        @_coconut_match_params('0 self, contentTypes, result')  #550 (line in Coconut source)
        def __call__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #550 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #550 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #550 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #550 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #550 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #550 (line in Coconut source)
            if not _coconut_match_check_2:  #554 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("contentTypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("result" in _coconut_match_kwargs)):  #554 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #554 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("contentTypes")  #554 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("result")  #554 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_6  #554 (line in Coconut source)
                    _coconut_match_set_name_contentTypes = _coconut_match_temp_7  #554 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_8  #554 (line in Coconut source)
                    if not _coconut_match_kwargs:  #554 (line in Coconut source)
                        _coconut_match_check_2 = True  #554 (line in Coconut source)
                if _coconut_match_check_2:  #554 (line in Coconut source)
                    self = _coconut_match_set_name_self  #554 (line in Coconut source)
                    contentTypes = _coconut_match_set_name_contentTypes  #554 (line in Coconut source)
                    result = _coconut_match_set_name_result  #554 (line in Coconut source)

                    return Verb(  #554 (line in Coconut source)
                        self.method, self.status, contentTypes, result)  #555 (line in Coconut source)




            if _coconut_match_check_2 is False:  #550 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __call__[A]', _coconut_match_args, _coconut_match_kwargs)  #550 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status'))  #554 (line in Coconut source)

Get = VerbOf(GET(), 200)  #560 (line in Coconut source)
#: type Post = Verb 'POST 200
Post = VerbOf(POST(), 200)  #562 (line in Coconut source)
#: type Put = Verb 'PUT 200
Put = VerbOf(PUT(), 200)  #564 (line in Coconut source)
#: type Delete = Verb 'DELETE 200
Delete = VerbOf(DELETE(), 200)  #566 (line in Coconut source)
#: type Patch = Verb 'PATCH 200
Patch = VerbOf(PATCH(), 200)  #568 (line in Coconut source)
#: type PostCreated = Verb 'POST 201
PostCreated = VerbOf(POST(), 201)  #570 (line in Coconut source)
#: type PutCreated = Verb 'PUT 201
PutCreated = VerbOf(PUT(), 201)  #572 (line in Coconut source)
#: type GetAccepted = Verb 'GET 202
GetAccepted = VerbOf(GET(), 202)  #574 (line in Coconut source)
#: type PostAccepted = Verb 'POST 202
PostAccepted = VerbOf(POST(), 202)  #576 (line in Coconut source)
#: type DeleteAccepted = Verb 'DELETE 202
DeleteAccepted = VerbOf(DELETE(), 202)  #578 (line in Coconut source)
#: type PatchAccepted = Verb 'PATCH 202
PatchAccepted = VerbOf(PATCH(), 202)  #580 (line in Coconut source)
#: type PutAccepted = Verb 'PUT 202
PutAccepted = VerbOf(PUT(), 202)  #582 (line in Coconut source)
#: type GetNonAuthoritative = Verb 'GET 203
GetNonAuthoritative = VerbOf(GET(), 203)  #584 (line in Coconut source)
#: type PostNonAuthoritative = Verb 'POST 203
PostNonAuthoritative = VerbOf(POST(), 203)  #586 (line in Coconut source)
#: type DeleteNonAuthoritative = Verb 'DELETE 203
DeleteNonAuthoritative = VerbOf(DELETE(), 203)  #588 (line in Coconut source)
#: type PatchNonAuthoritative = Verb 'PATCH 203
PatchNonAuthoritative = VerbOf(PATCH(), 203)  #590 (line in Coconut source)
#: type PutNonAuthoritative = Verb 'PUT 203
PutNonAuthoritative = VerbOf(PUT(), 203)  #592 (line in Coconut source)
#: type GetResetContent = Verb 'GET 205
GetResetContent = VerbOf(GET(), 205)  #594 (line in Coconut source)
#: type PostResetContent = Verb 'POST 205
PostResetContent = VerbOf(POST(), 205)  #596 (line in Coconut source)
#: type GetPartialContent = Verb 'GET 206
GetPartialContent = VerbOf(GET(), 206)  #598 (line in Coconut source)


class NoContentVerb(_coconut.NamedTuple("NoContentVerb", [("method", 'StdMethod')]), Endpoint[NoContent]):  #601 (line in Coconut source)
    """
    data NoContentVerb (method :: k1)
    -- a status of 204, and no body, whatever the request accepts
    """  #605 (line in Coconut source)


    #: type GetNoContent = NoContentVerb 'GET
    __slots__ = ()  #601 (line in Coconut source)
    _coconut_is_data = True  #601 (line in Coconut source)
    __match_args__ = ('method',)  #601 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #601 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #601 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #601 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #601 (line in Coconut source)
    def __eq__(self, other):  #601 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #601 (line in Coconut source)
    def __hash__(self):  #601 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #601 (line in Coconut source)
    if not TYPE_CHECKING:  #601 (line in Coconut source)
        method: StdMethod  #601 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #601 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #601 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #601 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #601 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #601 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method,) = _coconut.data_field_getters(1)  #601 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #601 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method',))  #601 (line in Coconut source)

GetNoContent = NoContentVerb(GET())  #609 (line in Coconut source)
#: type PostNoContent = NoContentVerb 'POST
PostNoContent = NoContentVerb(POST())  #611 (line in Coconut source)
#: type DeleteNoContent = NoContentVerb 'DELETE
DeleteNoContent = NoContentVerb(DELETE())  #613 (line in Coconut source)
#: type PatchNoContent = NoContentVerb 'PATCH
PatchNoContent = NoContentVerb(PATCH())  #615 (line in Coconut source)
#: type PutNoContent = NoContentVerb 'PUT
PutNoContent = NoContentVerb(PUT())  #617 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #620 (line in Coconut source)
if TYPE_CHECKING:  #620 (line in Coconut source)
    class _coconut_data_fields_WithStatus(_coconut.typing.Tuple['int', '_coconut_typevar_A_29'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_29]):  #620 (line in Coconut source)
        __match_args__ = ('status', 'result')  #620 (line in Coconut source)
        def __new__(cls, status: 'int', result: '_coconut_typevar_A_29'):  #620 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #620 (line in Coconut source)
        @_coconut.property  #620 (line in Coconut source)
        def status(self) -> 'int':  #620 (line in Coconut source)
            raise _coconut.NotImplementedError()  #620 (line in Coconut source)
        @_coconut.property  #620 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_29':  #620 (line in Coconut source)
            raise _coconut.NotImplementedError()  #620 (line in Coconut source)
else:  #620 (line in Coconut source)
    class _coconut_data_fields_WithStatus(_coconut.NamedTuple("WithStatus", [("status", 'int'), ("result", '_coconut_typevar_A_29')]), _coconut.typing.Generic[_coconut_typevar_A_29]):  #620 (line in Coconut source)
        __slots__ = ()  #620 (line in Coconut source)
class WithStatus(_coconut_data_fields_WithStatus[_coconut_typevar_A_29], _coconut.typing.Generic[_coconut_typevar_A_29]):  #620 (line in Coconut source)
    """
    newtype WithStatus (k :: Nat) a = WithStatus a
    -- a UVerb's result: one of its statuses, and a value of that one's type
    """  #624 (line in Coconut source)


    __slots__ = ()  #620 (line in Coconut source)
    _coconut_is_data = True  #620 (line in Coconut source)
    __match_args__ = ('status', 'result')  #620 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #620 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #620 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #620 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #620 (line in Coconut source)
    def __eq__(self, other):  #620 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #620 (line in Coconut source)
    def __hash__(self):  #620 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #620 (line in Coconut source)
    if not TYPE_CHECKING:  #620 (line in Coconut source)
        status: int  #620 (line in Coconut source)
        result: _coconut_typevar_A_29  #620 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #620 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #620 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #620 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #620 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #620 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, result,) = _coconut.data_field_getters(2)  #620 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #620 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'result'))  #620 (line in Coconut source)

class UVerb(_coconut.NamedTuple("UVerb", [("method", 'StdMethod'), ("contentTypes", 'ContentTypes'), ("results", 'T.Mapping[int, T.Any]')]),  #627 (line in Coconut source)
    Endpoint[WithStatus[T.Any]]):  #631 (line in Coconut source)
    """
    data UVerb (method :: StdMethod) (contentTypes :: [Type]) (as :: [Type])
    -- results of several types, one for each status:
    --  UVerb(GET(), [JSON], {200: User, 303: WithHeaders([...], NoContent), 404: str}),
    --  whose handler ends with WithStatus(200, user)
    """  #637 (line in Coconut source)


    __slots__ = ()  #627 (line in Coconut source)
    _coconut_is_data = True  #627 (line in Coconut source)
    __match_args__ = ('method', 'contentTypes', 'results')  #627 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #627 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #627 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #627 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #627 (line in Coconut source)
    def __eq__(self, other):  #627 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #627 (line in Coconut source)
    def __hash__(self):  #627 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #627 (line in Coconut source)
    if not TYPE_CHECKING:  #627 (line in Coconut source)
        method: StdMethod  #627 (line in Coconut source)
        contentTypes: ContentTypes  #627 (line in Coconut source)
        results: T.Mapping[int, T.Any]  #627 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #627 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #627 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #627 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #627 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #627 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, contentTypes, results,) = _coconut.data_field_getters(3)  #627 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #627 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'contentTypes', 'results'))  #627 (line in Coconut source)

class Raw(_coconut.collections.namedtuple("Raw", ()), Api[Application, T.Callable[[T.Any,], ClientM[Response[bytes]]]]):  #640 (line in Coconut source)
    """
    data Raw
    -- any application of Network.Wai. The path that it's given is what's left
    --  of it. A client has the method as an argument.
    """  #645 (line in Coconut source)


    __slots__ = ()  #640 (line in Coconut source)
    _coconut_is_data = True  #640 (line in Coconut source)
    __match_args__ = ()  #640 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #640 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #640 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #640 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #640 (line in Coconut source)
    def __eq__(self, other):  #640 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #640 (line in Coconut source)
    def __hash__(self):  #640 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #640 (line in Coconut source)
    if not TYPE_CHECKING:  #640 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #640 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #640 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #640 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #640 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #640 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #640 (line in Coconut source)

class EmptyAPI(_coconut.collections.namedtuple("EmptyAPI", ()), Api[T.Any, T.Any]):  #648 (line in Coconut source)
    """
    data EmptyAPI = EmptyAPI
    -- an API that there isn't anything in
    """  #652 (line in Coconut source)


    __slots__ = ()  #648 (line in Coconut source)
    _coconut_is_data = True  #648 (line in Coconut source)
    __match_args__ = ()  #648 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #648 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #648 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #648 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #648 (line in Coconut source)
    def __eq__(self, other):  #648 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #648 (line in Coconut source)
    def __hash__(self):  #648 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #648 (line in Coconut source)
    if not TYPE_CHECKING:  #648 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #648 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #648 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #648 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #648 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #648 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #648 (line in Coconut source)

class NamedRoutes(_coconut.NamedTuple("NamedRoutes", [("routes", 'T.Any')]), Api[T.Any, T.Any]):  #655 (line in Coconut source)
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
    """  #672 (line in Coconut source)

    __slots__ = ()  #655 (line in Coconut source)
    _coconut_is_data = True  #655 (line in Coconut source)
    __match_args__ = ('routes',)  #655 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #655 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #655 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #655 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #655 (line in Coconut source)
    def __eq__(self, other):  #655 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #655 (line in Coconut source)
    def __hash__(self):  #655 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #655 (line in Coconut source)
    if not TYPE_CHECKING:  #655 (line in Coconut source)
        routes: T.Any  #655 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #655 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #655 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #655 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #655 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #655 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (routes,) = _coconut.data_field_getters(1)  #655 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #655 (line in Coconut source)

    def named(self) -> T.Dict[str, Api[T.Any, T.Any]]:  #674 (line in Coconut source)
        """The routes, by name, in the order that they were written in."""  #675 (line in Coconut source)
        return {name: x for name, x in vars(self.routes).items() if (isinstance)(x, Api)}  #676 (line in Coconut source)


    # Streams:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('routes',))  #676 (line in Coconut source)

_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #682 (line in Coconut source)
if TYPE_CHECKING:  #682 (line in Coconut source)
    class _coconut_data_fields_StreamOf(_coconut.typing.Tuple['StdMethod', 'int', 'T.Any', 'T.Type[Accept]', 'TypeForm[_coconut_typevar_A_30]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_30]):  #682 (line in Coconut source)
        __match_args__ = ('method', 'status', 'framing', 'contentType', 'result')  #682 (line in Coconut source)
        def __new__(cls,  #682 (line in Coconut source)
            method: 'StdMethod',  #683 (line in Coconut source)
            status: 'int',  #684 (line in Coconut source)
            framing: 'T.Any',  #685 (line in Coconut source)
            contentType: 'T.Type[Accept]',  #686 (line in Coconut source)
            result: 'TypeForm[_coconut_typevar_A_30]'):  #687 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #682 (line in Coconut source)
        @_coconut.property  #682 (line in Coconut source)
        def method(self) -> 'StdMethod':  #682 (line in Coconut source)
            raise _coconut.NotImplementedError()  #682 (line in Coconut source)
        @_coconut.property  #682 (line in Coconut source)
        def status(self) -> 'int':  #682 (line in Coconut source)
            raise _coconut.NotImplementedError()  #682 (line in Coconut source)
        @_coconut.property  #682 (line in Coconut source)
        def framing(self) -> 'T.Any':  #682 (line in Coconut source)
            raise _coconut.NotImplementedError()  #682 (line in Coconut source)
        @_coconut.property  #682 (line in Coconut source)
        def contentType(self) -> 'T.Type[Accept]':  #682 (line in Coconut source)
            raise _coconut.NotImplementedError()  #682 (line in Coconut source)
        @_coconut.property  #682 (line in Coconut source)
        def result(self) -> 'TypeForm[_coconut_typevar_A_30]':  #682 (line in Coconut source)
            raise _coconut.NotImplementedError()  #682 (line in Coconut source)
else:  #682 (line in Coconut source)
    class _coconut_data_fields_StreamOf(_coconut.NamedTuple("StreamOf", [("method", 'StdMethod'), ("status", 'int'), ("framing", 'T.Any'), ("contentType", 'T.Type[Accept]'), ("result", 'TypeForm[_coconut_typevar_A_30]')]), _coconut.typing.Generic[_coconut_typevar_A_30]):  #682 (line in Coconut source)
        __slots__ = ()  #682 (line in Coconut source)
class StreamOf(_coconut_data_fields_StreamOf[_coconut_typevar_A_30],  #682 (line in Coconut source)
    Endpoint[ConduitT[T.Any, _coconut_typevar_A_30, T.Any]], _coconut.typing.Generic[_coconut_typevar_A_30]):  #688 (line in Coconut source)
    """
    data Stream (method :: k1) (status :: Nat) (framing :: Type) (contentType :: Type) (a :: Type)
    """  #691 (line in Coconut source)


    __slots__ = ()  #682 (line in Coconut source)
    _coconut_is_data = True  #682 (line in Coconut source)
    __match_args__ = ('method', 'status', 'framing', 'contentType', 'result')  #682 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #682 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #682 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #682 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #682 (line in Coconut source)
    def __eq__(self, other):  #682 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #682 (line in Coconut source)
    def __hash__(self):  #682 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #682 (line in Coconut source)
    if not TYPE_CHECKING:  #682 (line in Coconut source)
        method: StdMethod  #682 (line in Coconut source)
        status: int  #682 (line in Coconut source)
        framing: T.Any  #682 (line in Coconut source)
        contentType: T.Type[Accept]  #682 (line in Coconut source)
        result: TypeForm[_coconut_typevar_A_30]  #682 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #682 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #682 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #682 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #682 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #682 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status, framing, contentType, result,) = _coconut.data_field_getters(5)  #682 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #682 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status', 'framing', 'contentType', 'result'))  #682 (line in Coconut source)

_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #694 (line in Coconut source)

def Stream(  #694 (line in Coconut source)
    method: StdMethod,  #695 (line in Coconut source)
    status: int,  #696 (line in Coconut source)
    framing: T.Any,  #697 (line in Coconut source)
    contentType: T.Type[Accept],  #698 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_31]  #699 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_31]:  #700 (line in Coconut source)
    """
    data Stream (method :: k1) (status :: Nat) (framing :: Type) (contentType :: Type) (a :: Type)
    -- values that are sent as they're made, by a conduit (or from any iterable):
    --  see Servant.API.Stream
    """  #705 (line in Coconut source)
    return StreamOf(method, status, framing, contentType, tp)  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Stream)  #694 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #709 (line in Coconut source)

def StreamGet(  #709 (line in Coconut source)
    framing: T.Any,  #710 (line in Coconut source)
    contentType: T.Type[Accept],  #711 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_32]  #712 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_32]:  #713 (line in Coconut source)
    """
    type StreamGet = Stream 'GET 200
    -- StreamGet(NewlineFraming, JSON, User)
    """  #717 (line in Coconut source)
    return StreamOf(GET(), 200, framing, contentType, tp)  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(StreamGet)  #709 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #721 (line in Coconut source)

def StreamPost(  #721 (line in Coconut source)
    framing: T.Any,  #722 (line in Coconut source)
    contentType: T.Type[Accept],  #723 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_33]  #724 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_33]:  #725 (line in Coconut source)
    """
    type StreamPost = Stream 'POST 200
    """  #728 (line in Coconut source)
    return StreamOf(POST(), 200, framing, contentType, tp)  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(StreamPost)  #721 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #732 (line in Coconut source)
if TYPE_CHECKING:  #732 (line in Coconut source)
    class _coconut_data_fields_StreamBody(_coconut.typing.Tuple['T.Any', 'T.Type[Accept]', 'T.Type[_coconut_typevar_A_34]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_34]):  #732 (line in Coconut source)
        __match_args__ = ('framing', 'contentType', 'bodyType')  #732 (line in Coconut source)
        def __new__(cls,  #732 (line in Coconut source)
            framing: 'T.Any',  #733 (line in Coconut source)
            contentType: 'T.Type[Accept]',  #734 (line in Coconut source)
            bodyType: 'T.Type[_coconut_typevar_A_34]'):  #735 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #732 (line in Coconut source)
        @_coconut.property  #732 (line in Coconut source)
        def framing(self) -> 'T.Any':  #732 (line in Coconut source)
            raise _coconut.NotImplementedError()  #732 (line in Coconut source)
        @_coconut.property  #732 (line in Coconut source)
        def contentType(self) -> 'T.Type[Accept]':  #732 (line in Coconut source)
            raise _coconut.NotImplementedError()  #732 (line in Coconut source)
        @_coconut.property  #732 (line in Coconut source)
        def bodyType(self) -> 'T.Type[_coconut_typevar_A_34]':  #732 (line in Coconut source)
            raise _coconut.NotImplementedError()  #732 (line in Coconut source)
else:  #732 (line in Coconut source)
    class _coconut_data_fields_StreamBody(_coconut.NamedTuple("StreamBody", [("framing", 'T.Any'), ("contentType", 'T.Type[Accept]'), ("bodyType", 'T.Type[_coconut_typevar_A_34]')]), _coconut.typing.Generic[_coconut_typevar_A_34]):  #732 (line in Coconut source)
        __slots__ = ()  #732 (line in Coconut source)
class StreamBody(_coconut_data_fields_StreamBody[_coconut_typevar_A_34],  #732 (line in Coconut source)
    Combinator[  #736 (line in Coconut source)
    T.Tuple[ConduitT[T.Any, _coconut_typevar_A_34, T.Any]], T.Tuple[ConduitT[T.Any, _coconut_typevar_A_34, T.Any]]], _coconut.typing.Generic[_coconut_typevar_A_34]):  #737 (line in Coconut source)
    """
    data StreamBody' (mods :: [Type]) (framing :: Type) (contentType :: Type) (a :: Type)
    -- a body that's read as it arrives, which is a conduit
    """  #742 (line in Coconut source)


    # What there is in an API:


    __slots__ = ()  #732 (line in Coconut source)
    _coconut_is_data = True  #732 (line in Coconut source)
    __match_args__ = ('framing', 'contentType', 'bodyType')  #732 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #732 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #732 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #732 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #732 (line in Coconut source)
    def __eq__(self, other):  #732 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #732 (line in Coconut source)
    def __hash__(self):  #732 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #732 (line in Coconut source)
    if not TYPE_CHECKING:  #732 (line in Coconut source)
        framing: T.Any  #732 (line in Coconut source)
        contentType: T.Type[Accept]  #732 (line in Coconut source)
        bodyType: T.Type[_coconut_typevar_A_34]  #732 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #732 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #732 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #732 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #732 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #732 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (framing, contentType, bodyType,) = _coconut.data_field_getters(3)  #732 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #732 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('framing', 'contentType', 'bodyType'))  #732 (line in Coconut source)

class Route(_coconut.NamedTuple("Route", [("parts", 'T.Tuple[T.Any, ...]'), ("endpoint", 'Api[T.Any, T.Any]'), ("handle", '_coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...]], T.Any]')])):  #748 (line in Coconut source)
    """
    One way through an API: what there is along it, what's at the end, and how
    to find what handles it in the API's server, given all of its arguments.
    """  #756 (line in Coconut source)


    __slots__ = ()  #748 (line in Coconut source)
    _coconut_is_data = True  #748 (line in Coconut source)
    __match_args__ = ('parts', 'endpoint', 'handle')  #748 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #748 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #748 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #748 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #748 (line in Coconut source)
    def __eq__(self, other):  #748 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #748 (line in Coconut source)
    def __hash__(self):  #748 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #748 (line in Coconut source)
    if not TYPE_CHECKING:  #748 (line in Coconut source)
        parts: T.Tuple[T.Any, ...]  #748 (line in Coconut source)
        endpoint: Api[T.Any, T.Any]  #748 (line in Coconut source)
        handle: _coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...]], T.Any]  #748 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #748 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #748 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #748 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #748 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #748 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts, endpoint, handle,) = _coconut.data_field_getters(3)  #748 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #748 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts', 'endpoint', 'handle'))  #748 (line in Coconut source)

def countArgs(parts: T.Tuple[T.Any, ...], kind: str) -> int:  #759 (line in Coconut source)
    """
    How many arguments some parts have, of a kind that's "serverArgs",
    "clientArgs", or "linkArgs".
    """  #763 (line in Coconut source)
    return sum((0 if (isinstance)(part, str) else getattr(part, kind) for part in parts))  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countArgs)  #759 (line in Coconut source)


@_coconut_tco  #767 (line in Coconut source)
def _through(route: Route, choose: _coconut.typing.Callable[[T.Any], T.Any]) -> Route:  #767 (line in Coconut source)
    """A route of one of an API's parts, whose server is chosen from the whole one."""  #768 (line in Coconut source)
    return _coconut_tail_call_of(route._replace)(handle=lambda server, args: route.handle(choose(server), args))  #769 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #767 (line in Coconut source)


@_coconut_tco  #772 (line in Coconut source)
def _after_parts(parts: T.Tuple[T.Any, ...], n: int, route: Route) -> Route:  #772 (line in Coconut source)
    """A route that has n arguments before it, for some parts, which its server is a function of."""  #773 (line in Coconut source)
    return _coconut_tail_call_of(route._replace)(  #774 (line in Coconut source)
        parts=(*parts, *route.parts),  #775 (line in Coconut source)
        handle=lambda server, args: route.handle(  #776 (line in Coconut source)
            server(*args[:n]) if n else server, args[n:]))  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_parts)  #772 (line in Coconut source)


if TYPE_CHECKING:  #782 (line in Coconut source)
    def routesOf(api: Api[T.Any, T.Any]) -> T.List[Route]:  #782 (line in Coconut source)
        """
    routesOf :: API -> [Route]
    -- all of an API's routes, in order. Anything that works from an API can be
    --  made from these.
    """  #782 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #790 (line in Coconut source)
            apis = api.apis  #789 (line in Coconut source)
            return [_through(route, _coconut.operator.itemgetter((i))) for i, api in enumerate(apis) for route in routesOf(api)]  #790 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #792 (line in Coconut source)
            _coconut_case_api_0 = api  #792 (line in Coconut source)
            return [  #793 (line in Coconut source)
                _through(route, _coconut_complex_partial(getattr, {1: name}, 2, ()))  #794 (line in Coconut source)
                for name, inner in _coconut_case_api_0.named().items()  #795 (line in Coconut source)
                for route in routesOf(inner)]  #796 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #798 (line in Coconut source)
        if _coconut.isinstance(api, Under) and _coconut.is_instance(api.api, _coconut_case_instance_0) and _coconut.bool():  #798 (line in Coconut source)
            _coconut_case_parts_0 = api.path  #799 (line in Coconut source)
            _coconut_case_end_0 = api.api  #799 (line in Coconut source)
            return [Route(_coconut_case_parts_0, _coconut_case_end_0, lambda server, args: server(*args)),]  #799 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #801 (line in Coconut source)
            _coconut_case_api_1 = _coconut_sentinel  #801 (line in Coconut source)
            _coconut_case_parts_1 = api.path  #802 (line in Coconut source)
            return [_after_parts(_coconut_case_parts_1, countArgs(_coconut_case_parts_1, "serverArgs"), route)  #802 (line in Coconut source)
                for route in routesOf(_coconut_case_api_1)]  #803 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #805 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_1):  #805 (line in Coconut source)
            _coconut_case_end_1 = api  #805 (line in Coconut source)
            return [Route((), _coconut_case_end_1, lambda server, _: server()),]  #805 (line in Coconut source)
        if _coconut.isinstance(api, EmptyAPI):  #806 (line in Coconut source)
            return []  #806 (line in Coconut source)
        _coconut_case_end_2 = api  #807 (line in Coconut source)
        return [Route((), _coconut_case_end_2, lambda server, _: server),]  #807 (line in Coconut source)


else:  #782 (line in Coconut source)
    @_coconut_match_params('0 api', {"api": 'Api[T.Any, T.Any]', "return": 'T.List[Route]'})  #782 (line in Coconut source)
    def routesOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #782 (line in Coconut source)
        """
    routesOf :: API -> [Route]
    -- all of an API's routes, in order. Anything that works from an API can be
    --  made from these.
    """  #782 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #782 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #782 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #782 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #782 (line in Coconut source)
        if not _coconut_match_check_3:  #789 (line in Coconut source)
            if _coconut_match_args_len == 1:  #789 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #789 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Several):  #789 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Several, 'Several', 1)  #789 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #789 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_10[0]  #789 (line in Coconut source)
                        if not _coconut_match_kwargs:  #789 (line in Coconut source)
                            _coconut_match_check_3 = True  #789 (line in Coconut source)
            if _coconut_match_check_3:  #789 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #789 (line in Coconut source)

                return [_through(route, _coconut.operator.itemgetter((i))) for i, api in enumerate(apis) for route in routesOf(api)]  #790 (line in Coconut source)

        if not _coconut_match_check_3:  #792 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #792 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)):  #792 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #792 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, NamedRoutes):  #792 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_11  #792 (line in Coconut source)
                    if not _coconut_match_kwargs:  #792 (line in Coconut source)
                        _coconut_match_check_3 = True  #792 (line in Coconut source)
            if _coconut_match_check_3:  #792 (line in Coconut source)
                api = _coconut_match_set_name_api  #792 (line in Coconut source)

                return [_through(route, _coconut_complex_partial(getattr, {1: name}, 2, ()))  #794 (line in Coconut source)
                    for name, inner in api.named().items()  #795 (line in Coconut source)
                    for route in routesOf(inner)]  #796 (line in Coconut source)

        if not _coconut_match_check_3:  #798 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #798 (line in Coconut source)
            if _coconut_match_args_len == 1:  #798 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #798 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Under):  #798 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Under, 'Under', 2)  #798 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #798 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_13[0]  #798 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_13[1], Endpoint):  #798 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_13[1]  #798 (line in Coconut source)
                            if not _coconut_match_kwargs:  #798 (line in Coconut source)
                                _coconut_match_check_3 = True  #798 (line in Coconut source)
            if _coconut_match_check_3:  #798 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #798 (line in Coconut source)
                end = _coconut_match_set_name_end  #798 (line in Coconut source)

                return [Route(parts, end, lambda server, args: server(*args)),]  #799 (line in Coconut source)

        if not _coconut_match_check_3:  #801 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #801 (line in Coconut source)
            if _coconut_match_args_len == 1:  #801 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #801 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Under):  #801 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Under, 'Under', 2)  #801 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #801 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_15[0]  #801 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_15[1]  #801 (line in Coconut source)
                        if not _coconut_match_kwargs:  #801 (line in Coconut source)
                            _coconut_match_check_3 = True  #801 (line in Coconut source)
            if _coconut_match_check_3:  #801 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #801 (line in Coconut source)
                api = _coconut_match_set_name_api  #801 (line in Coconut source)

                return [_after_parts(parts, countArgs(parts, "serverArgs"), route)  #802 (line in Coconut source)
                    for route in routesOf(api)]  #803 (line in Coconut source)

        if not _coconut_match_check_3:  #805 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #805 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #805 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #805 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, Endpoint):  #805 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_16  #805 (line in Coconut source)
                    if not _coconut_match_kwargs:  #805 (line in Coconut source)
                        _coconut_match_check_3 = True  #805 (line in Coconut source)
            if _coconut_match_check_3:  #805 (line in Coconut source)
                end = _coconut_match_set_name_end  #805 (line in Coconut source)

                return [Route((), end, lambda server, _: server()),]  #805 (line in Coconut source)

        if not _coconut_match_check_3:  #806 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #806 (line in Coconut source)
            if _coconut_match_args_len == 1:  #806 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #806 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, EmptyAPI):  #806 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, EmptyAPI, 'EmptyAPI', 0)  #806 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #806 (line in Coconut source)
                        if not _coconut_match_kwargs:  #806 (line in Coconut source)
                            _coconut_match_check_3 = True  #806 (line in Coconut source)
            if _coconut_match_check_3:  #806 (line in Coconut source)

                return []  #806 (line in Coconut source)

        if not _coconut_match_check_3:  #807 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #807 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #807 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #807 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_19  #807 (line in Coconut source)
                if not _coconut_match_kwargs:  #807 (line in Coconut source)
                    _coconut_match_check_3 = True  #807 (line in Coconut source)
            if _coconut_match_check_3:  #807 (line in Coconut source)
                end = _coconut_match_set_name_end  #807 (line in Coconut source)

                return [Route((), end, lambda server, _: server),]  #807 (line in Coconut source)



        if _coconut_match_check_3 is False:  #782 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def routesOf', _coconut_match_args, _coconut_match_kwargs)  #782 (line in Coconut source)




if TYPE_CHECKING:  #810 (line in Coconut source)
    @_coconut_tco  #810 (line in Coconut source)
    def eachRoute(api: Api[T.Any, T.Any], state: T.Any, kind: str, always: bool, supply: _coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...], T.Any], T.Any], finish: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #810 (line in Coconut source)
        """
    What an API's client is, or all its links: whatever finish makes at the end
    of each route, from a state that supply(part, args, state) has been through
    for each part. A path with arguments (or any that has an endpoint after it,
    if always) is a function of them.
    """  #810 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #825 (line in Coconut source)
            apis = api.apis  #825 (line in Coconut source)
            return tuple((eachRoute(api, state, kind, always, supply, finish) for api in apis))  #826 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #828 (line in Coconut source)
            _coconut_case_api_2 = api  #834 (line in Coconut source)
            return _types.SimpleNamespace(**{  #834 (line in Coconut source)
                name: eachRoute(inner, state, kind, always, supply, finish)  #835 (line in Coconut source)
                for name, inner in _coconut_case_api_2.named().items()})  #836 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #838 (line in Coconut source)
            parts = api.path  #838 (line in Coconut source)
            _coconut_case_api_3 = api.api  #838 (line in Coconut source)
            ends = (isinstance)(_coconut_case_api_3, Endpoint)  #839 (line in Coconut source)
            after = lambda args: _after(parts, _checked(parts, kind, args), state, kind, supply)  #840 (line in Coconut source)
            rest = lambda args: finish(_coconut_case_api_3, after(args)) if ends else eachRoute(  #841 (line in Coconut source)
                _coconut_case_api_3, after(args), kind, always, supply, finish)  #842 (line in Coconut source)
            return (  #844 (line in Coconut source)
                (lambda *args: rest(args))  #845 (line in Coconut source)
                if countArgs(parts, kind) or (ends and always)  #846 (line in Coconut source)
                else rest(()))  #847 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #849 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_2):  #850 (line in Coconut source)
            _coconut_case_end_3 = api  #850 (line in Coconut source)
            return ((lambda: finish(_coconut_case_end_3, state)) if always else finish(_coconut_case_end_3, state))  #850 (line in Coconut source)
        _coconut_case_end_4 = api  #852 (line in Coconut source)
        return finish(_coconut_case_end_4, state)  #852 (line in Coconut source)


else:  #810 (line in Coconut source)
    @_coconut_tco  #810 (line in Coconut source)
    @_coconut_match_params('0 api, state, kind, always, supply, finish', {"api": 'Api[T.Any, T.Any]', "state": 'T.Any', "kind": 'str', "always": 'bool', "supply": '_coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...], T.Any], T.Any]', "finish": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "return": 'T.Any'})  #810 (line in Coconut source)
    def eachRoute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #810 (line in Coconut source)
        """
    What an API's client is, or all its links: whatever finish makes at the end
    of each route, from a state that supply(part, args, state) has been through
    for each part. A path with arguments (or any that has an endpoint after it,
    if always) is a function of them.
    """  #810 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #810 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #810 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #810 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #810 (line in Coconut source)
        if not _coconut_match_check_4:  #825 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #825 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #825 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #825 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #825 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #825 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #825 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #825 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #825 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Several):  #825 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_20, Several, 'Several', 1)  #825 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_21  #825 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_22  #825 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_23  #825 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_24  #825 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_25  #825 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #825 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_26[0]  #825 (line in Coconut source)
                        if not _coconut_match_kwargs:  #825 (line in Coconut source)
                            _coconut_match_check_4 = True  #825 (line in Coconut source)
            if _coconut_match_check_4:  #825 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #825 (line in Coconut source)
                state = _coconut_match_set_name_state  #825 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #825 (line in Coconut source)
                always = _coconut_match_set_name_always  #825 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #825 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #825 (line in Coconut source)

                return tuple((eachRoute(api, state, kind, always, supply, finish) for api in apis))  #826 (line in Coconut source)

        if not _coconut_match_check_4:  #827 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #827 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len <= 6) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #827 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #827 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #827 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #827 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #827 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #827 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #827 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, NamedRoutes):  #827 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_27  #827 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_28  #827 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_29  #827 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_30  #827 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_31  #827 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_32  #827 (line in Coconut source)
                    if not _coconut_match_kwargs:  #827 (line in Coconut source)
                        _coconut_match_check_4 = True  #827 (line in Coconut source)
            if _coconut_match_check_4:  #827 (line in Coconut source)
                api = _coconut_match_set_name_api  #827 (line in Coconut source)
                state = _coconut_match_set_name_state  #827 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #827 (line in Coconut source)
                always = _coconut_match_set_name_always  #827 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #827 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #827 (line in Coconut source)

                return _coconut_tail_call_of(_types.SimpleNamespace)(**{  #834 (line in Coconut source)
                    name: eachRoute(inner, state, kind, always, supply, finish)  #835 (line in Coconut source)
                    for name, inner in api.named().items()})  #836 (line in Coconut source)

        if not _coconut_match_check_4:  #838 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #838 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #838 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #838 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #838 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #838 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #838 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #838 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #838 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Under):  #838 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_33, Under, 'Under', 2)  #838 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_34  #838 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_35  #838 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_36  #838 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_37  #838 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_38  #838 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #838 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_39[0]  #838 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_39[1]  #838 (line in Coconut source)
                        if not _coconut_match_kwargs:  #838 (line in Coconut source)
                            _coconut_match_check_4 = True  #838 (line in Coconut source)
            if _coconut_match_check_4:  #838 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #838 (line in Coconut source)
                api = _coconut_match_set_name_api  #838 (line in Coconut source)
                state = _coconut_match_set_name_state  #838 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #838 (line in Coconut source)
                always = _coconut_match_set_name_always  #838 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #838 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #838 (line in Coconut source)

                ends = (isinstance)(api, Endpoint)  #839 (line in Coconut source)
                after = lambda args: _after(parts, _checked(parts, kind, args), state, kind, supply)  #840 (line in Coconut source)
                rest = lambda args: finish(api, after(args)) if ends else eachRoute(  #841 (line in Coconut source)
                    api, after(args), kind, always, supply, finish)  #842 (line in Coconut source)
                if countArgs(parts, kind) or (ends and always):  #846 (line in Coconut source)
                    return (lambda *args: rest(args))  #845 (line in Coconut source)
                return _coconut_tail_call_of(rest)(())  #847 (line in Coconut source)

        if not _coconut_match_check_4:  #849 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #849 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("end" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ("always" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #849 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Endpoint):  #849 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #849 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #849 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_args[3]  #849 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #849 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_40  #849 (line in Coconut source)
                    if not _coconut_match_kwargs:  #849 (line in Coconut source)
                        _coconut_match_check_4 = True  #849 (line in Coconut source)
            if _coconut_match_check_4:  #849 (line in Coconut source)
                end = _coconut_match_set_name_end  #849 (line in Coconut source)
                state = _coconut_match_set_name_state  #849 (line in Coconut source)
                always = _coconut_match_set_name_always  #849 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #849 (line in Coconut source)

                if always:  #850 (line in Coconut source)
                    return (lambda: finish(end, state))  #850 (line in Coconut source)
                return _coconut_tail_call_of(finish)(end, state)  #850 (line in Coconut source)

        if not _coconut_match_check_4:  #852 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #852 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("end" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #852 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #852 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #852 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #852 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_match_temp_41  #852 (line in Coconut source)
                if not _coconut_match_kwargs:  #852 (line in Coconut source)
                    _coconut_match_check_4 = True  #852 (line in Coconut source)
            if _coconut_match_check_4:  #852 (line in Coconut source)
                end = _coconut_match_set_name_end  #852 (line in Coconut source)
                state = _coconut_match_set_name_state  #852 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #852 (line in Coconut source)

                return _coconut_tail_call_of(finish)(end, state)  #852 (line in Coconut source)



        if _coconut_match_check_4 is False:  #810 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eachRoute', _coconut_match_args, _coconut_match_kwargs)  #810 (line in Coconut source)




if TYPE_CHECKING:  #855 (line in Coconut source)
    @_coconut_tco  #855 (line in Coconut source)
    def hoistRoutes(api: Api[T.Any, T.Any], kind: str, nat: _coconut.typing.Callable[[T.Any], T.Any], handlers: T.Any) -> T.Any:  #855 (line in Coconut source)
        """
    An API's server or client (whose arguments are of a kind that's "serverArgs"
    or "clientArgs"), with nat done to whatever each of its functions gives.
    """  #855 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #866 (line in Coconut source)
            apis = api.apis  #866 (line in Coconut source)
            return tuple((hoistRoutes(api, kind, nat, one) for api, one in zip(apis, handlers)))  #867 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #868 (line in Coconut source)
            _coconut_case_api_4 = api  #868 (line in Coconut source)
            return _types.SimpleNamespace(**{  #868 (line in Coconut source)
                name: hoistRoutes(inner, kind, nat, getattr(handlers, name))  #869 (line in Coconut source)
                for name, inner in _coconut_case_api_4.named().items()})  #870 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #872 (line in Coconut source)
        if _coconut.isinstance(api, Under) and _coconut.is_instance(api.api, _coconut_case_instance_3) and _coconut.bool():  #873 (line in Coconut source)
            _coconut_case_handler_0 = handlers  #877 (line in Coconut source)
            return lambda *args: nat(_coconut_case_handler_0(*args))  #877 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #878 (line in Coconut source)
            _coconut_case_api_5 = _coconut_sentinel  #878 (line in Coconut source)
            parts = api.path  #878 (line in Coconut source)
            go = _coconut_partial(hoistRoutes, _coconut_case_api_5, kind, nat)  #879 (line in Coconut source)
            return (lambda *args: go(handlers(*args))) if countArgs(parts, kind) else go(handlers)  #880 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #881 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_4):  #881 (line in Coconut source)
            _coconut_case_handler_1 = handlers  #881 (line in Coconut source)
            return lambda: nat(_coconut_case_handler_1())  #881 (line in Coconut source)
        _coconut_case_item_0 = api  #882 (line in Coconut source)
        if kind == "clientArgs" and _coconut.bool():  #882 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Raw)  #882 (line in Coconut source)
            _coconut_case_handler_2 = handlers  #882 (line in Coconut source)
            return lambda method: nat(_coconut_case_handler_2(method))  #882 (line in Coconut source)
        _coconut_case_handler_3 = handlers  #883 (line in Coconut source)
        return _coconut_case_handler_3  #883 (line in Coconut source)


else:  #855 (line in Coconut source)
    @_coconut_tco  #855 (line in Coconut source)
    @_coconut_match_params('0 api, kind, nat, handlers', {"api": 'Api[T.Any, T.Any]', "kind": 'str', "nat": '_coconut.typing.Callable[[T.Any], T.Any]', "handlers": 'T.Any', "return": 'T.Any'})  #855 (line in Coconut source)
    def hoistRoutes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #855 (line in Coconut source)
        """
    An API's server or client (whose arguments are of a kind that's "serverArgs"
    or "clientArgs"), with nat done to whatever each of its functions gives.
    """  #855 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #855 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #855 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #855 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #855 (line in Coconut source)
        if not _coconut_match_check_5:  #866 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #866 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #866 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #866 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #866 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #866 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #866 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Several):  #866 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_42, Several, 'Several', 1)  #866 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_43  #866 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_44  #866 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_45  #866 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #866 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_46[0]  #866 (line in Coconut source)
                        if not _coconut_match_kwargs:  #866 (line in Coconut source)
                            _coconut_match_check_5 = True  #866 (line in Coconut source)
            if _coconut_match_check_5:  #866 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #866 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #866 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #866 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #866 (line in Coconut source)

                return tuple((hoistRoutes(api, kind, nat, one) for api, one in zip(apis, handlers)))  #867 (line in Coconut source)

        if not _coconut_match_check_5:  #868 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #868 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #868 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #868 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #868 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #868 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #868 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, NamedRoutes):  #868 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_47  #868 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_48  #868 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_49  #868 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_50  #868 (line in Coconut source)
                    if not _coconut_match_kwargs:  #868 (line in Coconut source)
                        _coconut_match_check_5 = True  #868 (line in Coconut source)
            if _coconut_match_check_5:  #868 (line in Coconut source)
                api = _coconut_match_set_name_api  #868 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #868 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #868 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #868 (line in Coconut source)

                return _coconut_tail_call_of(_types.SimpleNamespace)(**{  #868 (line in Coconut source)
                    name: hoistRoutes(inner, kind, nat, getattr(handlers, name))  #869 (line in Coconut source)
                    for name, inner in api.named().items()})  #870 (line in Coconut source)

        if not _coconut_match_check_5:  #872 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #872 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #872 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #872 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #872 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #872 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Under):  #872 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_match_temp_51, Under, 'Under', 2)  #872 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_52  #872 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_53  #872 (line in Coconut source)
                    if (_coconut_match_temp_54 is not None) and (  #872 (line in Coconut source)
                        (isinstance)(_coconut_match_temp_54[1], Endpoint)):  #873 (line in Coconut source)
                        if not _coconut_match_kwargs:  #872 (line in Coconut source)
                            _coconut_match_check_5 = True  #872 (line in Coconut source)
            if _coconut_match_check_5:  #872 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #872 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #872 (line in Coconut source)

                return lambda *args: nat(handler(*args))  #877 (line in Coconut source)

        if not _coconut_match_check_5:  #878 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #878 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #878 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #878 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #878 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #878 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #878 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Under):  #878 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_55, Under, 'Under', 2)  #878 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_56  #878 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_57  #878 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_58  #878 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #878 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_59[0]  #878 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_59[1]  #878 (line in Coconut source)
                        if not _coconut_match_kwargs:  #878 (line in Coconut source)
                            _coconut_match_check_5 = True  #878 (line in Coconut source)
            if _coconut_match_check_5:  #878 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #878 (line in Coconut source)
                api = _coconut_match_set_name_api  #878 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #878 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #878 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #878 (line in Coconut source)

                go = _coconut_partial(hoistRoutes, api, kind, nat)  #879 (line in Coconut source)
                if countArgs(parts, kind):  #880 (line in Coconut source)
                    return (lambda *args: go(handlers(*args)))  #880 (line in Coconut source)
                return _coconut_tail_call_of(go)(handlers)  #880 (line in Coconut source)

        if not _coconut_match_check_5:  #881 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #881 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #881 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Endpoint):  #881 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #881 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #881 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_60  #881 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_61  #881 (line in Coconut source)
                    if not _coconut_match_kwargs:  #881 (line in Coconut source)
                        _coconut_match_check_5 = True  #881 (line in Coconut source)
            if _coconut_match_check_5:  #881 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #881 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #881 (line in Coconut source)

                return lambda: nat(handler())  #881 (line in Coconut source)

        if not _coconut_match_check_5:  #882 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #882 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #882 (line in Coconut source)
                if _coconut_match_args[1] == "clientArgs":  #882 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #882 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #882 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #882 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Raw):  #882 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_62, Raw, 'Raw', 0)  #882 (line in Coconut source)
                        _coconut_match_set_name_nat = _coconut_match_temp_63  #882 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_64  #882 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #882 (line in Coconut source)
                            if not _coconut_match_kwargs:  #882 (line in Coconut source)
                                _coconut_match_check_5 = True  #882 (line in Coconut source)
            if _coconut_match_check_5:  #882 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #882 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #882 (line in Coconut source)

                return lambda method: nat(handler(method))  #882 (line in Coconut source)

        if not _coconut_match_check_5:  #883 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #883 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #883 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #883 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_66  #883 (line in Coconut source)
                if not _coconut_match_kwargs:  #883 (line in Coconut source)
                    _coconut_match_check_5 = True  #883 (line in Coconut source)
            if _coconut_match_check_5:  #883 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #883 (line in Coconut source)

                return handler  #883 (line in Coconut source)



        if _coconut_match_check_5 is False:  #855 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hoistRoutes', _coconut_match_args, _coconut_match_kwargs)  #855 (line in Coconut source)




def _checked(  #886 (line in Coconut source)
    parts: T.Tuple[T.Any, ...],  #887 (line in Coconut source)
    kind: str,  #888 (line in Coconut source)
    args: T.Tuple[T.Any, ...]  #889 (line in Coconut source)
    ) -> T.Tuple[T.Any, ...]:  #890 (line in Coconut source)
    wants = [part for part in parts if countArgs((part,), kind)]  #891 (line in Coconut source)
    if len(args) != len(wants):  #892 (line in Coconut source)
        raise TypeError(  #893 (line in Coconut source)
            f"this route takes {len(wants)} arguments ({', '.join(map(repr, wants))}), but {len(args)} were given")  #894 (line in Coconut source)
    return args  #896 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #886 (line in Coconut source)


if TYPE_CHECKING:  #899 (line in Coconut source)
    @_coconut_tco  #899 (line in Coconut source)
    def _after(parts: T.Any, args: T.Any, state: T.Any, kind: str, supply: T.Any) -> T.Any:  #899 (line in Coconut source)
        """The state that supply makes from these parts and their arguments."""  #899 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #902 (line in Coconut source)
            return state  #902 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) >= 1:  #903 (line in Coconut source)
            part = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #903 (line in Coconut source)
            rest = _coconut.tuple(parts)[1:]  #903 (line in Coconut source)
            n = countArgs((part,), kind)  #904 (line in Coconut source)
            return _after(rest, args[n:], supply(part, args[:n], state), kind, supply)  #905 (line in Coconut source)


        raise _coconut.NotImplementedError  #899 (line in Coconut source)
else:  #899 (line in Coconut source)
    @_coconut_tco  #899 (line in Coconut source)
    @_coconut_match_params('1 parts, args, state, kind, supply', {"parts": 'T.Any', "args": 'T.Any', "state": 'T.Any', "kind": 'str', "supply": 'T.Any', "return": 'T.Any'})  #899 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #899 (line in Coconut source)
        """The state that supply makes from these parts and their arguments."""  #899 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #899 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #899 (line in Coconut source)
        while True:  #899 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #899 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #899 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #899 (line in Coconut source)
            if not _coconut_match_check_6:  #902 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("state" not in _coconut_match_kwargs):  #902 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #902 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[2]  #902 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) == 0):  #902 (line in Coconut source)
                        if not _coconut_match_kwargs:  #902 (line in Coconut source)
                            _coconut_match_check_6 = True  #902 (line in Coconut source)
                if _coconut_match_check_6:  #902 (line in Coconut source)
                    state = _coconut_match_set_name_state  #902 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #902 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), _, state, _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #902 (line in Coconut source)

                    return state  #902 (line in Coconut source)

            if not _coconut_match_check_6:  #903 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)):  #903 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #903 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #903 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #903 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("kind")  #903 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #903 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) >= 1):  #903 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_68[0]  #903 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_69  #903 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_temp_70  #903 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_71  #903 (line in Coconut source)
                        _coconut_match_set_name_supply = _coconut_match_temp_72  #903 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut.tuple(_coconut_match_temp_68)[1:]  #903 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_73  #903 (line in Coconut source)
                        if not _coconut_match_kwargs:  #903 (line in Coconut source)
                            _coconut_match_check_6 = True  #903 (line in Coconut source)
                if _coconut_match_check_6:  #903 (line in Coconut source)
                    part = _coconut_match_set_name_part  #903 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #903 (line in Coconut source)
                    args = _coconut_match_set_name_args  #903 (line in Coconut source)
                    state = _coconut_match_set_name_state  #903 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #903 (line in Coconut source)
                    supply = _coconut_match_set_name_supply  #903 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #903 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((part,) + rest, args, state, kind, supply)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #903 (line in Coconut source)

                    n = countArgs((part,), kind)  #904 (line in Coconut source)
                    try:  #905 (line in Coconut source)
                        _coconut_tre_check_0 = _after is _coconut_recursive_func_0  #905 (line in Coconut source)
                    except _coconut.NameError:  #905 (line in Coconut source)
                        _coconut_tre_check_0 = False  #905 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #905 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(rest, args[n:], supply(part, args[:n], state), kind, supply)  #905 (line in Coconut source)
                        continue  #905 (line in Coconut source)
                    else:  #905 (line in Coconut source)
                        return _coconut_tail_call_of(_after)(rest, args[n:], supply(part, args[:n], state), kind, supply)  #905 (line in Coconut source)




            if _coconut_match_check_6 is False:  #899 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _after', _coconut_match_args, _coconut_match_kwargs)  #899 (line in Coconut source)
            return None  #899 (line in Coconut source)

    _coconut_recursive_func_0 = _after  #899 (line in Coconut source)



__all__ = [  #908 (line in Coconut source)
    "Api",  #909 (line in Coconut source)
    "Endpoint",  #910 (line in Coconut source)
    "Several",  #911 (line in Coconut source)
    "Under",  #912 (line in Coconut source)
    "Combinator",  #913 (line in Coconut source)
    "Steps",  #914 (line in Coconut source)
    "CaptureOf",  #915 (line in Coconut source)
    "Capture",  #916 (line in Coconut source)
    "Capture_",  #917 (line in Coconut source)
    "CaptureAll",  #918 (line in Coconut source)
    "QueryParamOf",  #919 (line in Coconut source)
    "QueryParam",  #920 (line in Coconut source)
    "QueryParam_",  #921 (line in Coconut source)
    "QueryParams",  #922 (line in Coconut source)
    "QueryFlag",  #923 (line in Coconut source)
    "QueryString",  #924 (line in Coconut source)
    "HeaderOf",  #925 (line in Coconut source)
    "Header",  #926 (line in Coconut source)
    "Header_",  #927 (line in Coconut source)
    "Host",  #928 (line in Coconut source)
    "ReqBodyOf",  #929 (line in Coconut source)
    "ReqBody",  #930 (line in Coconut source)
    "ReqBody_",  #931 (line in Coconut source)
    "RemoteHost",  #932 (line in Coconut source)
    "IsSecure",  #933 (line in Coconut source)
    "HttpVersion",  #934 (line in Coconut source)
    "Vault",  #935 (line in Coconut source)
    "WithResource",  #936 (line in Coconut source)
    "Summary",  #937 (line in Coconut source)
    "Description",  #938 (line in Coconut source)
    "OperationId",  #939 (line in Coconut source)
    "Fragment",  #940 (line in Coconut source)
    "WithNamedContext",  #941 (line in Coconut source)
    "BasicAuthData",  #942 (line in Coconut source)
    "BasicAuth",  #943 (line in Coconut source)
    "AuthenticatedRequest",  #944 (line in Coconut source)
    "AuthProtect",  #945 (line in Coconut source)
    "Verb",  #946 (line in Coconut source)
    "VerbOf",  #947 (line in Coconut source)
    "Get",  #948 (line in Coconut source)
    "Post",  #949 (line in Coconut source)
    "Put",  #950 (line in Coconut source)
    "Delete",  #951 (line in Coconut source)
    "Patch",  #952 (line in Coconut source)
    "PostCreated",  #953 (line in Coconut source)
    "PutCreated",  #954 (line in Coconut source)
    "GetAccepted",  #955 (line in Coconut source)
    "PostAccepted",  #956 (line in Coconut source)
    "DeleteAccepted",  #957 (line in Coconut source)
    "PatchAccepted",  #958 (line in Coconut source)
    "PutAccepted",  #959 (line in Coconut source)
    "GetNonAuthoritative",  #960 (line in Coconut source)
    "PostNonAuthoritative",  #961 (line in Coconut source)
    "DeleteNonAuthoritative",  #962 (line in Coconut source)
    "PatchNonAuthoritative",  #963 (line in Coconut source)
    "PutNonAuthoritative",  #964 (line in Coconut source)
    "GetResetContent",  #965 (line in Coconut source)
    "PostResetContent",  #966 (line in Coconut source)
    "GetPartialContent",  #967 (line in Coconut source)
    "NoContentVerb",  #968 (line in Coconut source)
    "GetNoContent",  #969 (line in Coconut source)
    "PostNoContent",  #970 (line in Coconut source)
    "DeleteNoContent",  #971 (line in Coconut source)
    "PatchNoContent",  #972 (line in Coconut source)
    "PutNoContent",  #973 (line in Coconut source)
    "WithStatus",  #974 (line in Coconut source)
    "UVerb",  #975 (line in Coconut source)
    "Raw",  #976 (line in Coconut source)
    "EmptyAPI",  #977 (line in Coconut source)
    "NamedRoutes",  #978 (line in Coconut source)
    "StreamOf",  #979 (line in Coconut source)
    "Stream",  #980 (line in Coconut source)
    "StreamGet",  #981 (line in Coconut source)
    "StreamPost",  #982 (line in Coconut source)
    "StreamBody",  #983 (line in Coconut source)
    "Route",  #984 (line in Coconut source)
    "countArgs",  #985 (line in Coconut source)
    "routesOf",  #986 (line in Coconut source)
    "eachRoute",  #987 (line in Coconut source)
    "hoistRoutes"]  #988 (line in Coconut source)
