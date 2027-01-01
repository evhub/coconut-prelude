#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc9d6dd1e

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
        return Several((*self.apis, other) if (_coconut.isinstance)(self, Several) else (self, other))  #58 (line in Coconut source)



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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (apis,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #65 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #65 (line in Coconut source)
        __iter_getitem__ = None  #65 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, api,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #73 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #73 (line in Coconut source)
        __iter_getitem__ = None  #73 (line in Coconut source)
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
        return (Under(_parts(self), other)  #141 (line in Coconut source)
            if (_coconut.isinstance)(other, Api)  #142 (line in Coconut source)
            else Steps((*_parts(self), *_parts(other))))  #143 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #140 (line in Coconut source)

_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #147 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #147 (line in Coconut source)
if TYPE_CHECKING:  #147 (line in Coconut source)
    class _coconut_data_fields_Steps(_coconut.typing.Tuple['T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #147 (line in Coconut source)
        __match_args__ = ('parts',)  #147 (line in Coconut source)
        def __new__(cls, parts: 'T.Tuple[T.Any, ...]') -> 'Steps[_coconut.typing.Any, _coconut.typing.Any]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def parts(self) -> 'T.Tuple[T.Any, ...]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    class _coconut_data_fields_Steps(_coconut.NamedTuple("Steps", [("parts", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #147 (line in Coconut source)
        __slots__ = ()  #147 (line in Coconut source)
class Steps(_coconut_data_fields_Steps[_coconut_typevar_S_4, _coconut_typevar_C_4], Combinator[_coconut_typevar_S_4, _coconut_typevar_C_4], _coconut.typing.Generic[_coconut_typevar_S_4, _coconut_typevar_C_4]):  #147 (line in Coconut source)
    """Several parts of a route."""  #148 (line in Coconut source)


    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('parts',)  #147 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #147 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #147 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        parts: T.Tuple[T.Any, ...]  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #147 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #147 (line in Coconut source)
        __iter_getitem__ = None  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #147 (line in Coconut source)

if TYPE_CHECKING:  #151 (line in Coconut source)
    def _parts(path: T.Any) -> T.Tuple[T.Any, ...]:  #151 (line in Coconut source)
        """What a path is made of: names, and combinators."""  #151 (line in Coconut source)

        if _coconut.isinstance(path, str):  #154 (line in Coconut source)
            _coconut_case_path_0 = path  #154 (line in Coconut source)
            return tuple((name for name in _coconut_case_path_0.split("/") if name))  #154 (line in Coconut source)
        if _coconut.isinstance(path, Steps):  #155 (line in Coconut source)
            parts = path.parts  #155 (line in Coconut source)
            return parts  #155 (line in Coconut source)
        return (path,)  #156 (line in Coconut source)


else:  #151 (line in Coconut source)
    @_coconut_match_params('0 path', {"path": 'T.Any', "return": 'T.Tuple[T.Any, ...]'})  #151 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        """What a path is made of: names, and combinators."""  #151 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #151 (line in Coconut source)
        if not _coconut_match_check_0:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #154 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, str):  #154 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_0  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                path = _coconut_match_set_name_path  #154 (line in Coconut source)

                return tuple((name for name in path.split("/") if name))  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Steps):  #155 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_1, Steps, 'Steps', 1)  #155 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #155 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_2[0]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #155 (line in Coconut source)

                return parts  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #156 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_3  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_match_check_0:  #156 (line in Coconut source)
                path = _coconut_match_set_name_path  #156 (line in Coconut source)

                return (path,)  #156 (line in Coconut source)



        if _coconut_match_check_0 is False:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)




_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #159 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #159 (line in Coconut source)
if TYPE_CHECKING:  #159 (line in Coconut source)
    class _coconut_data_fields_CaptureOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #159 (line in Coconut source)
        __match_args__ = ('mods', 'captureName', 'captureType')  #159 (line in Coconut source)
        def __new__(cls,  #159 (line in Coconut source)
            mods: 'Modifiers',  #160 (line in Coconut source)
            captureName: 'str',  #161 (line in Coconut source)
            captureType: 'T.Any') -> 'CaptureOf[_coconut.typing.Any, _coconut.typing.Any]':  #162 (line in Coconut source)
            raise _coconut.NotImplementedError()  #159 (line in Coconut source)
        @_coconut.property  #159 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #159 (line in Coconut source)
            raise _coconut.NotImplementedError()  #159 (line in Coconut source)
        @_coconut.property  #159 (line in Coconut source)
        def captureName(self) -> 'str':  #159 (line in Coconut source)
            raise _coconut.NotImplementedError()  #159 (line in Coconut source)
        @_coconut.property  #159 (line in Coconut source)
        def captureType(self) -> 'T.Any':  #159 (line in Coconut source)
            raise _coconut.NotImplementedError()  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    class _coconut_data_fields_CaptureOf(_coconut.NamedTuple("CaptureOf", [("mods", 'Modifiers'), ("captureName", 'str'), ("captureType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #159 (line in Coconut source)
        __slots__ = ()  #159 (line in Coconut source)
class CaptureOf(_coconut_data_fields_CaptureOf[_coconut_typevar_S_5, _coconut_typevar_C_5],  #159 (line in Coconut source)
    Combinator[_coconut_typevar_S_5, _coconut_typevar_C_5], _coconut.typing.Generic[_coconut_typevar_S_5, _coconut_typevar_C_5]):  #163 (line in Coconut source)
    """
    data Capture' mods sym a
    -- what a Capture is
    """  #167 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('mods', 'captureName', 'captureType')  #159 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #159 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #159 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        mods: Modifiers  #159 (line in Coconut source)
        captureName: str  #159 (line in Coconut source)
        captureType: T.Any  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, captureName, captureType,) = _coconut.data_field_getters(3)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #159 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #159 (line in Coconut source)
        __iter_getitem__ = None  #159 (line in Coconut source)
    linkArgs = 1  #168 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'captureName', 'captureType'))  #168 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #171 (line in Coconut source)

def Capture(name: str, tp: TypeForm[_coconut_typevar_A_4]) -> CaptureOf[(_coconut.typing.Tuple[_coconut_typevar_A_4,]), (_coconut.typing.Tuple[_coconut_typevar_A_4,])]:  #171 (line in Coconut source)
    """
    type Capture = Capture' '[] :: Symbol -> Type -> Type
    -- part of the path, by way of Web.HttpApiData: "users" / Capture("id", int)
    """  #175 (line in Coconut source)
    return CaptureOf([], name, tp)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture)  #171 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #180 (line in Coconut source)

@T.overload  #179 (line in Coconut source)
def Capture_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Strict], T.Type[Required], Description])], name: str, tp: TypeForm[_coconut_typevar_A_5]) -> CaptureOf[(_coconut.typing.Tuple[_coconut_typevar_A_5,]), (_coconut.typing.Tuple[_coconut_typevar_A_5,])]:  # pyright: ignore[reportOverlappingOverload]  #180 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #180 (line in Coconut source)



_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #184 (line in Coconut source)

@T.overload  #183 (line in Coconut source)
def Capture_(  #184 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Lenient], T.Type[Required], Description])],  #185 (line in Coconut source)
    name: str,  #186 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_6]  #187 (line in Coconut source)
    ) -> CaptureOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_6],]), (_coconut.typing.Tuple[_coconut_typevar_A_6,])]:  #188 (line in Coconut source)
    ...  #184 (line in Coconut source)



def Capture_(mods: Modifiers, name: str, tp: T.Any) -> T.Any:  #191 (line in Coconut source)
    """
    data Capture' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    -- Capture_([Lenient], "id", int) is an Either, for a handler that wants to
    --  know about the ones that can't be parsed (which no other route gets)
    """  #196 (line in Coconut source)
    return CaptureOf(mods, name, tp)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Capture_)  #191 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #200 (line in Coconut source)
if TYPE_CHECKING:  #200 (line in Coconut source)
    class _coconut_data_fields_CaptureAll(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_7]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #200 (line in Coconut source)
        __match_args__ = ('captureName', 'captureType')  #200 (line in Coconut source)
        def __new__(cls,  #200 (line in Coconut source)
            captureName: 'str',  #201 (line in Coconut source)
            captureType: 'TypeForm[_coconut_typevar_A_7]'):  #202 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def captureName(self) -> 'str':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
        @_coconut.property  #200 (line in Coconut source)
        def captureType(self) -> 'TypeForm[_coconut_typevar_A_7]':  #200 (line in Coconut source)
            raise _coconut.NotImplementedError()  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    class _coconut_data_fields_CaptureAll(_coconut.NamedTuple("CaptureAll", [("captureName", 'str'), ("captureType", 'TypeForm[_coconut_typevar_A_7]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #200 (line in Coconut source)
        __slots__ = ()  #200 (line in Coconut source)
class CaptureAll(_coconut_data_fields_CaptureAll[_coconut_typevar_A_7],  #200 (line in Coconut source)
    Combinator[T.Tuple[T.Sequence[_coconut_typevar_A_7]], T.Tuple[T.Sequence[_coconut_typevar_A_7]]], _coconut.typing.Generic[_coconut_typevar_A_7]):  #203 (line in Coconut source)
    """
    data CaptureAll (sym :: Symbol) (a :: Type)
    -- all of the rest of the path
    """  #207 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ('captureName', 'captureType')  #200 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #200 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #200 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        captureName: str  #200 (line in Coconut source)
        captureType: TypeForm[_coconut_typevar_A_7]  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #200 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captureName, captureType,) = _coconut.data_field_getters(2)  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #200 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #200 (line in Coconut source)
        __iter_getitem__ = None  #200 (line in Coconut source)
    linkArgs = 1  #208 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captureName', 'captureType'))  #208 (line in Coconut source)

_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #211 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #211 (line in Coconut source)
if TYPE_CHECKING:  #211 (line in Coconut source)
    class _coconut_data_fields_QueryParamOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #211 (line in Coconut source)
        __match_args__ = ('mods', 'paramName', 'paramType')  #211 (line in Coconut source)
        def __new__(cls,  #211 (line in Coconut source)
            mods: 'Modifiers',  #212 (line in Coconut source)
            paramName: 'str',  #213 (line in Coconut source)
            paramType: 'T.Any') -> 'QueryParamOf[_coconut.typing.Any, _coconut.typing.Any]':  #214 (line in Coconut source)
            raise _coconut.NotImplementedError()  #211 (line in Coconut source)
        @_coconut.property  #211 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #211 (line in Coconut source)
            raise _coconut.NotImplementedError()  #211 (line in Coconut source)
        @_coconut.property  #211 (line in Coconut source)
        def paramName(self) -> 'str':  #211 (line in Coconut source)
            raise _coconut.NotImplementedError()  #211 (line in Coconut source)
        @_coconut.property  #211 (line in Coconut source)
        def paramType(self) -> 'T.Any':  #211 (line in Coconut source)
            raise _coconut.NotImplementedError()  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    class _coconut_data_fields_QueryParamOf(_coconut.NamedTuple("QueryParamOf", [("mods", 'Modifiers'), ("paramName", 'str'), ("paramType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #211 (line in Coconut source)
        __slots__ = ()  #211 (line in Coconut source)
class QueryParamOf(_coconut_data_fields_QueryParamOf[_coconut_typevar_S_6, _coconut_typevar_C_6],  #211 (line in Coconut source)
    Combinator[_coconut_typevar_S_6, _coconut_typevar_C_6], _coconut.typing.Generic[_coconut_typevar_S_6, _coconut_typevar_C_6]):  #215 (line in Coconut source)
    """
    data QueryParam' mods sym a
    -- what a QueryParam is
    """  #219 (line in Coconut source)
    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ('mods', 'paramName', 'paramType')  #211 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #211 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #211 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        mods: Modifiers  #211 (line in Coconut source)
        paramName: str  #211 (line in Coconut source)
        paramType: T.Any  #211 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #211 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #211 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #211 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #211 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #211 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #211 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, paramName, paramType,) = _coconut.data_field_getters(3)  #211 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #211 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #211 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #211 (line in Coconut source)
        __iter_getitem__ = None  #211 (line in Coconut source)
    linkArgs = 1  #220 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'paramName', 'paramType'))  #220 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #223 (line in Coconut source)

def QueryParam(name: str, tp: TypeForm[_coconut_typevar_A_8]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_8],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_8],])]:  #223 (line in Coconut source)
    """
    type QueryParam = QueryParam' '[Optional, Strict]
    -- ?name=value, or nothing if it isn't there
    """  #227 (line in Coconut source)
    return QueryParamOf([Optional, Strict], name, tp)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam)  #223 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #232 (line in Coconut source)

@T.overload  #231 (line in Coconut source)
def QueryParam_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], Description])], name: str, tp: TypeForm[_coconut_typevar_A_9]) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_9],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_9],])]:  # pyright: ignore[reportOverlappingOverload]  #232 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #232 (line in Coconut source)



_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #236 (line in Coconut source)

@T.overload  #235 (line in Coconut source)
def QueryParam_(  #236 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], Description])],  #237 (line in Coconut source)
    name: str,  #238 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_10]  #239 (line in Coconut source)
    ) -> QueryParamOf[(_coconut.typing.Tuple[_coconut_typevar_A_10,]), (_coconut.typing.Tuple[_coconut_typevar_A_10,])]:  #240 (line in Coconut source)
    ...  #236 (line in Coconut source)



_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #244 (line in Coconut source)

@T.overload  #243 (line in Coconut source)
def QueryParam_(  #244 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], T.Type[Lenient], Description])],  #245 (line in Coconut source)
    name: str,  #246 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11]  #247 (line in Coconut source)
    ) -> QueryParamOf[(_coconut.typing.Tuple[Maybe[Either[str, _coconut_typevar_A_11]],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_11],])]:  #248 (line in Coconut source)
    ...  #244 (line in Coconut source)



_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #252 (line in Coconut source)

@T.overload  #251 (line in Coconut source)
def QueryParam_(  #252 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], T.Type[Lenient], Description])],  #253 (line in Coconut source)
    name: str,  #254 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_12]  #255 (line in Coconut source)
    ) -> QueryParamOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_12],]), (_coconut.typing.Tuple[_coconut_typevar_A_12,])]:  #256 (line in Coconut source)
    ...  #252 (line in Coconut source)



def QueryParam_(mods: T.Any, name: str, tp: T.Any) -> T.Any:  #259 (line in Coconut source)
    """
    data QueryParam' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    -- QueryParam_([Required], "page", int) is an int (see Servant.API.Modifiers)
    """  #263 (line in Coconut source)
    return QueryParamOf(mods, name, tp)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(QueryParam_)  #259 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #267 (line in Coconut source)
if TYPE_CHECKING:  #267 (line in Coconut source)
    class _coconut_data_fields_QueryParams(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_13]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_13]):  #267 (line in Coconut source)
        __match_args__ = ('paramName', 'paramType')  #267 (line in Coconut source)
        def __new__(cls,  #267 (line in Coconut source)
            paramName: 'str',  #268 (line in Coconut source)
            paramType: 'TypeForm[_coconut_typevar_A_13]'):  #269 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #267 (line in Coconut source)
        @_coconut.property  #267 (line in Coconut source)
        def paramName(self) -> 'str':  #267 (line in Coconut source)
            raise _coconut.NotImplementedError()  #267 (line in Coconut source)
        @_coconut.property  #267 (line in Coconut source)
        def paramType(self) -> 'TypeForm[_coconut_typevar_A_13]':  #267 (line in Coconut source)
            raise _coconut.NotImplementedError()  #267 (line in Coconut source)
else:  #267 (line in Coconut source)
    class _coconut_data_fields_QueryParams(_coconut.NamedTuple("QueryParams", [("paramName", 'str'), ("paramType", 'TypeForm[_coconut_typevar_A_13]')]), _coconut.typing.Generic[_coconut_typevar_A_13]):  #267 (line in Coconut source)
        __slots__ = ()  #267 (line in Coconut source)
class QueryParams(_coconut_data_fields_QueryParams[_coconut_typevar_A_13],  #267 (line in Coconut source)
    Combinator[T.Tuple[T.Sequence[_coconut_typevar_A_13]], T.Tuple[T.Sequence[_coconut_typevar_A_13]]], _coconut.typing.Generic[_coconut_typevar_A_13]):  #270 (line in Coconut source)
    """
    data QueryParams (sym :: Symbol) (a :: Type)
    -- all of ?name=value&name=value (or name[]=value)
    """  #274 (line in Coconut source)
    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ('paramName', 'paramType')  #267 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #267 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #267 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        paramName: str  #267 (line in Coconut source)
        paramType: TypeForm[_coconut_typevar_A_13]  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #267 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName, paramType,) = _coconut.data_field_getters(2)  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #267 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #267 (line in Coconut source)
        __iter_getitem__ = None  #267 (line in Coconut source)
    linkArgs = 1  #275 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName', 'paramType'))  #275 (line in Coconut source)

class QueryFlag(_coconut.NamedTuple("QueryFlag", [("paramName", 'str')]), Combinator[T.Tuple[bool], T.Tuple[bool]]):  #278 (line in Coconut source)
    """
    data QueryFlag (sym :: Symbol)
    -- whether there's a ?name (without a value, or with "true" or "1")
    """  #282 (line in Coconut source)
    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ('paramName',)  #278 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #278 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #278 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        paramName: str  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paramName,) = _coconut.data_field_getters(1)  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #278 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #278 (line in Coconut source)
        __iter_getitem__ = None  #278 (line in Coconut source)
    linkArgs = 1  #283 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paramName',))  #283 (line in Coconut source)

class QueryString(_coconut.collections.namedtuple("QueryString", ()), Combinator[T.Tuple[Query], T.Tuple[Query]]):  #286 (line in Coconut source)
    """
    data QueryString
    -- all of the query string, whatever is in it
    """  #290 (line in Coconut source)


    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ()  #286 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #286 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #286 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #286 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #286 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #286 (line in Coconut source)
        __iter_getitem__ = None  #286 (line in Coconut source)

_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #293 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #293 (line in Coconut source)
if TYPE_CHECKING:  #293 (line in Coconut source)
    class _coconut_data_fields_HeaderOf(_coconut.typing.Tuple['Modifiers', 'str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #293 (line in Coconut source)
        __match_args__ = ('mods', 'headerName', 'headerType')  #293 (line in Coconut source)
        def __new__(cls,  #293 (line in Coconut source)
            mods: 'Modifiers',  #294 (line in Coconut source)
            headerName: 'str',  #295 (line in Coconut source)
            headerType: 'T.Any') -> 'HeaderOf[_coconut.typing.Any, _coconut.typing.Any]':  #296 (line in Coconut source)
            raise _coconut.NotImplementedError()  #293 (line in Coconut source)
        @_coconut.property  #293 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #293 (line in Coconut source)
            raise _coconut.NotImplementedError()  #293 (line in Coconut source)
        @_coconut.property  #293 (line in Coconut source)
        def headerName(self) -> 'str':  #293 (line in Coconut source)
            raise _coconut.NotImplementedError()  #293 (line in Coconut source)
        @_coconut.property  #293 (line in Coconut source)
        def headerType(self) -> 'T.Any':  #293 (line in Coconut source)
            raise _coconut.NotImplementedError()  #293 (line in Coconut source)
else:  #293 (line in Coconut source)
    class _coconut_data_fields_HeaderOf(_coconut.NamedTuple("HeaderOf", [("mods", 'Modifiers'), ("headerName", 'str'), ("headerType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #293 (line in Coconut source)
        __slots__ = ()  #293 (line in Coconut source)
class HeaderOf(_coconut_data_fields_HeaderOf[_coconut_typevar_S_7, _coconut_typevar_C_7],  #293 (line in Coconut source)
    Combinator[_coconut_typevar_S_7, _coconut_typevar_C_7], _coconut.typing.Generic[_coconut_typevar_S_7, _coconut_typevar_C_7]):  #297 (line in Coconut source)
    """
    data Header' mods sym a
    -- what a Header is
    """  #301 (line in Coconut source)


    __slots__ = ()  #293 (line in Coconut source)
    _coconut_is_data = True  #293 (line in Coconut source)
    __match_args__ = ('mods', 'headerName', 'headerType')  #293 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #293 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #293 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #293 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #293 (line in Coconut source)
    def __eq__(self, other):  #293 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #293 (line in Coconut source)
    def __hash__(self):  #293 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #293 (line in Coconut source)
    if not TYPE_CHECKING:  #293 (line in Coconut source)
        mods: Modifiers  #293 (line in Coconut source)
        headerName: str  #293 (line in Coconut source)
        headerType: T.Any  #293 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #293 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #293 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #293 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #293 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #293 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #293 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, headerName, headerType,) = _coconut.data_field_getters(3)  #293 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #293 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #293 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #293 (line in Coconut source)
        __iter_getitem__ = None  #293 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'headerName', 'headerType'))  #293 (line in Coconut source)

_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #304 (line in Coconut source)

def Header(name: str, tp: TypeForm[_coconut_typevar_A_14]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_14],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_14],])]:  #304 (line in Coconut source)
    """
    type Header = Header' '[Optional, Strict]
    -- a header of the request, or nothing if it isn't there
    """  #308 (line in Coconut source)
    return HeaderOf([Optional, Strict], name, tp)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header)  #304 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #313 (line in Coconut source)

@T.overload  #312 (line in Coconut source)
def Header_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], Description])], name: str, tp: TypeForm[_coconut_typevar_A_15]) -> HeaderOf[(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_15],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_15],])]:  # pyright: ignore[reportOverlappingOverload]  #313 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #313 (line in Coconut source)



_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #317 (line in Coconut source)

@T.overload  #316 (line in Coconut source)
def Header_(  #317 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], Description])],  #318 (line in Coconut source)
    name: str,  #319 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_16]  #320 (line in Coconut source)
    ) -> HeaderOf[(_coconut.typing.Tuple[_coconut_typevar_A_16,]), (_coconut.typing.Tuple[_coconut_typevar_A_16,])]:  #321 (line in Coconut source)
    ...  #317 (line in Coconut source)



_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #325 (line in Coconut source)

@T.overload  #324 (line in Coconut source)
def Header_(  #325 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Optional], T.Type[Strict], T.Type[Lenient], Description])],  #326 (line in Coconut source)
    name: str,  #327 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_17]  #328 (line in Coconut source)
    ) -> HeaderOf[(_coconut.typing.Tuple[Maybe[Either[str, _coconut_typevar_A_17]],]), (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_17],])]:  #329 (line in Coconut source)
    ...  #325 (line in Coconut source)



_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #333 (line in Coconut source)

@T.overload  #332 (line in Coconut source)
def Header_(  #333 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Required], T.Type[Strict], T.Type[Lenient], Description])],  #334 (line in Coconut source)
    name: str,  #335 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_18]  #336 (line in Coconut source)
    ) -> HeaderOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_18],]), (_coconut.typing.Tuple[_coconut_typevar_A_18,])]:  #337 (line in Coconut source)
    ...  #333 (line in Coconut source)



def Header_(mods: T.Any, name: str, tp: T.Any) -> T.Any:  #340 (line in Coconut source)
    """
    data Header' (mods :: [Type]) (sym :: Symbol) (a :: Type)
    """  #343 (line in Coconut source)
    return HeaderOf(mods, name, tp)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Header_)  #340 (line in Coconut source)


class Host(_coconut.NamedTuple("Host", [("hostName", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #347 (line in Coconut source)
    """
    data Host (sym :: Symbol)
    -- only for requests to this host
    """  #351 (line in Coconut source)
    __slots__ = ()  #347 (line in Coconut source)
    _coconut_is_data = True  #347 (line in Coconut source)
    __match_args__ = ('hostName',)  #347 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #347 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #347 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #347 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #347 (line in Coconut source)
    def __eq__(self, other):  #347 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #347 (line in Coconut source)
    def __hash__(self):  #347 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #347 (line in Coconut source)
    if not TYPE_CHECKING:  #347 (line in Coconut source)
        hostName: str  #347 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #347 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #347 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #347 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #347 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #347 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hostName,) = _coconut.data_field_getters(1)  #347 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #347 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #347 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #347 (line in Coconut source)
        __iter_getitem__ = None  #347 (line in Coconut source)
    serverArgs = 0  #352 (line in Coconut source)
    clientArgs = 0  #353 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hostName',))  #353 (line in Coconut source)

_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #356 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #356 (line in Coconut source)
if TYPE_CHECKING:  #356 (line in Coconut source)
    class _coconut_data_fields_ReqBodyOf(_coconut.typing.Tuple['Modifiers', 'ContentTypes', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #356 (line in Coconut source)
        __match_args__ = ('mods', 'contentTypes', 'bodyType')  #356 (line in Coconut source)
        def __new__(cls,  #356 (line in Coconut source)
            mods: 'Modifiers',  #357 (line in Coconut source)
            contentTypes: 'ContentTypes',  #358 (line in Coconut source)
            bodyType: 'T.Any') -> 'ReqBodyOf[_coconut.typing.Any, _coconut.typing.Any]':  #359 (line in Coconut source)
            raise _coconut.NotImplementedError()  #356 (line in Coconut source)
        @_coconut.property  #356 (line in Coconut source)
        def mods(self) -> 'Modifiers':  #356 (line in Coconut source)
            raise _coconut.NotImplementedError()  #356 (line in Coconut source)
        @_coconut.property  #356 (line in Coconut source)
        def contentTypes(self) -> 'ContentTypes':  #356 (line in Coconut source)
            raise _coconut.NotImplementedError()  #356 (line in Coconut source)
        @_coconut.property  #356 (line in Coconut source)
        def bodyType(self) -> 'T.Any':  #356 (line in Coconut source)
            raise _coconut.NotImplementedError()  #356 (line in Coconut source)
else:  #356 (line in Coconut source)
    class _coconut_data_fields_ReqBodyOf(_coconut.NamedTuple("ReqBodyOf", [("mods", 'Modifiers'), ("contentTypes", 'ContentTypes'), ("bodyType", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #356 (line in Coconut source)
        __slots__ = ()  #356 (line in Coconut source)
class ReqBodyOf(_coconut_data_fields_ReqBodyOf[_coconut_typevar_S_8, _coconut_typevar_C_8],  #356 (line in Coconut source)
    Combinator[_coconut_typevar_S_8, _coconut_typevar_C_8], _coconut.typing.Generic[_coconut_typevar_S_8, _coconut_typevar_C_8]):  #360 (line in Coconut source)
    """
    data ReqBody' mods contentTypes a
    -- what a ReqBody is
    """  #364 (line in Coconut source)


    __slots__ = ()  #356 (line in Coconut source)
    _coconut_is_data = True  #356 (line in Coconut source)
    __match_args__ = ('mods', 'contentTypes', 'bodyType')  #356 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #356 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #356 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #356 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #356 (line in Coconut source)
    def __eq__(self, other):  #356 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #356 (line in Coconut source)
    def __hash__(self):  #356 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #356 (line in Coconut source)
    if not TYPE_CHECKING:  #356 (line in Coconut source)
        mods: Modifiers  #356 (line in Coconut source)
        contentTypes: ContentTypes  #356 (line in Coconut source)
        bodyType: T.Any  #356 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #356 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #356 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #356 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #356 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #356 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #356 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mods, contentTypes, bodyType,) = _coconut.data_field_getters(3)  #356 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #356 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #356 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #356 (line in Coconut source)
        __iter_getitem__ = None  #356 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mods', 'contentTypes', 'bodyType'))  #356 (line in Coconut source)

if TYPE_CHECKING:  #367 (line in Coconut source)
    _coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #367 (line in Coconut source)
    def ReqBody(ctypes: ContentTypes, tp: TypeForm[_coconut_typevar_A_19]) -> ReqBodyOf[(_coconut.typing.Tuple[_coconut_typevar_A_19,]), (_coconut.typing.Tuple[_coconut_typevar_A_19,])]:  #367 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #367 (line in Coconut source)

        return ReqBodyOf([Required, Strict], ctypes, tp)  #373 (line in Coconut source)


else:  #367 (line in Coconut source)
    @_coconut_match_params('0 ctypes, tp', {"ctypes": 'ContentTypes'})  #367 (line in Coconut source)
    def ReqBody(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #367 (line in Coconut source)
        """
    type ReqBody = ReqBody' '[Required, Strict]
    -- the body, in one of these content types: ReqBody([JSON], User)
    """  #367 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #367 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #367 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #367 (line in Coconut source)
        if not _coconut_match_check_1:  #373 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #373 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctypes")  #373 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #373 (line in Coconut source)
                _coconut_match_set_name_ctypes = _coconut_match_temp_4  #373 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #373 (line in Coconut source)
                if not _coconut_match_kwargs:  #373 (line in Coconut source)
                    _coconut_match_check_1 = True  #373 (line in Coconut source)
            if _coconut_match_check_1:  #373 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #373 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #373 (line in Coconut source)

                return ReqBodyOf([Required, Strict], ctypes, tp)  #373 (line in Coconut source)



        if _coconut_match_check_1 is False:  #367 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ReqBody[A]', _coconut_match_args, _coconut_match_kwargs)  #367 (line in Coconut source)




_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  # pyright: ignore[reportOverlappingOverload]  #377 (line in Coconut source)

@T.overload  #376 (line in Coconut source)
def ReqBody_(mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Strict], T.Type[Required], Description])], ctypes: ContentTypes, tp: TypeForm[_coconut_typevar_A_20]) -> ReqBodyOf[(_coconut.typing.Tuple[_coconut_typevar_A_20,]), (_coconut.typing.Tuple[_coconut_typevar_A_20,])]:  # pyright: ignore[reportOverlappingOverload]  #377 (line in Coconut source)
    ...  # pyright: ignore[reportOverlappingOverload]  #377 (line in Coconut source)



_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #381 (line in Coconut source)

@T.overload  #380 (line in Coconut source)
def ReqBody_(  #381 (line in Coconut source)
    mods: _coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Lenient], T.Type[Required], Description])],  #382 (line in Coconut source)
    ctypes: ContentTypes,  #383 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_21]  #384 (line in Coconut source)
    ) -> ReqBodyOf[(_coconut.typing.Tuple[Either[str, _coconut_typevar_A_21],]), (_coconut.typing.Tuple[_coconut_typevar_A_21,])]:  #385 (line in Coconut source)
    ...  #381 (line in Coconut source)



def ReqBody_(mods: Modifiers, ctypes: ContentTypes, tp: T.Any) -> T.Any:  #388 (line in Coconut source)
    """
    data ReqBody' (mods :: [Type]) (contentTypes :: [Type]) (a :: Type)
    -- ReqBody_([Lenient], [JSON], User) is an Either, for a handler that wants
    --  to know about the ones that can't be parsed
    """  #393 (line in Coconut source)
    return ReqBodyOf(mods, ctypes, tp)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ReqBody_)  #388 (line in Coconut source)


class RemoteHost(_coconut.collections.namedtuple("RemoteHost", ()), Combinator[T.Tuple[SockAddr], T.Tuple[()]]):  #397 (line in Coconut source)
    """
    data RemoteHost
    -- gives the handler the address that the request is from
    """  #401 (line in Coconut source)
    __slots__ = ()  #397 (line in Coconut source)
    _coconut_is_data = True  #397 (line in Coconut source)
    __match_args__ = ()  #397 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #397 (line in Coconut source)
    def __eq__(self, other):  #397 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #397 (line in Coconut source)
    def __hash__(self):  #397 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #397 (line in Coconut source)
    if not TYPE_CHECKING:  #397 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #397 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #397 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #397 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #397 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #397 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #397 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #397 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #397 (line in Coconut source)
        __iter_getitem__ = None  #397 (line in Coconut source)
    clientArgs = 0  #402 (line in Coconut source)


class IsSecure(_coconut.collections.namedtuple("IsSecure", ()), Combinator[T.Tuple[bool], T.Tuple[()]]):  #405 (line in Coconut source)
    """
    data IsSecure = Secure | NotSecure
    -- gives the handler whether the request came over HTTPS
    """  #409 (line in Coconut source)
    __slots__ = ()  #405 (line in Coconut source)
    _coconut_is_data = True  #405 (line in Coconut source)
    __match_args__ = ()  #405 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #405 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #405 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #405 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #405 (line in Coconut source)
    def __eq__(self, other):  #405 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #405 (line in Coconut source)
    def __hash__(self):  #405 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #405 (line in Coconut source)
    if not TYPE_CHECKING:  #405 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #405 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #405 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #405 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #405 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #405 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #405 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #405 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #405 (line in Coconut source)
        __iter_getitem__ = None  #405 (line in Coconut source)
    clientArgs = 0  #410 (line in Coconut source)


class HttpVersion(_coconut.collections.namedtuple("HttpVersion", ()), Combinator[T.Tuple[_HttpVersion], T.Tuple[()]]):  #413 (line in Coconut source)
    """
    data HttpVersion = HttpVersion {httpMajor :: Int, httpMinor :: Int}
    -- gives the handler the request's version of HTTP
    """  #417 (line in Coconut source)
    __slots__ = ()  #413 (line in Coconut source)
    _coconut_is_data = True  #413 (line in Coconut source)
    __match_args__ = ()  #413 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #413 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #413 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #413 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #413 (line in Coconut source)
    def __eq__(self, other):  #413 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #413 (line in Coconut source)
    def __hash__(self):  #413 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #413 (line in Coconut source)
    if not TYPE_CHECKING:  #413 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #413 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #413 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #413 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #413 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #413 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #413 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #413 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #413 (line in Coconut source)
        __iter_getitem__ = None  #413 (line in Coconut source)
    clientArgs = 0  #418 (line in Coconut source)


class Vault(_coconut.collections.namedtuple("Vault", ()), Combinator[T.Tuple[_Vault.Vault], T.Tuple[()]]):  #421 (line in Coconut source)
    """
    type Vault = Vault RealWorld
    -- gives the handler what middleware has put in the request's vault
    """  #425 (line in Coconut source)
    __slots__ = ()  #421 (line in Coconut source)
    _coconut_is_data = True  #421 (line in Coconut source)
    __match_args__ = ()  #421 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #421 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #421 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #421 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #421 (line in Coconut source)
    def __eq__(self, other):  #421 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #421 (line in Coconut source)
    def __hash__(self):  #421 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #421 (line in Coconut source)
    if not TYPE_CHECKING:  #421 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #421 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #421 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #421 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #421 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #421 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #421 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #421 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #421 (line in Coconut source)
        __iter_getitem__ = None  #421 (line in Coconut source)
    clientArgs = 0  #426 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #429 (line in Coconut source)
if TYPE_CHECKING:  #429 (line in Coconut source)
    class _coconut_data_fields_WithResource(_coconut.typing.Tuple['TypeForm[_coconut_typevar_A_22]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_22]):  #429 (line in Coconut source)
        __match_args__ = ('resourceType',)  #429 (line in Coconut source)
        def __new__(cls, resourceType: 'TypeForm[_coconut_typevar_A_22]'):  #429 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #429 (line in Coconut source)
        @_coconut.property  #429 (line in Coconut source)
        def resourceType(self) -> 'TypeForm[_coconut_typevar_A_22]':  #429 (line in Coconut source)
            raise _coconut.NotImplementedError()  #429 (line in Coconut source)
else:  #429 (line in Coconut source)
    class _coconut_data_fields_WithResource(_coconut.NamedTuple("WithResource", [("resourceType", 'TypeForm[_coconut_typevar_A_22]')]), _coconut.typing.Generic[_coconut_typevar_A_22]):  #429 (line in Coconut source)
        __slots__ = ()  #429 (line in Coconut source)
class WithResource(_coconut_data_fields_WithResource[_coconut_typevar_A_22], Combinator[T.Tuple[_coconut_typevar_A_22], T.Tuple[()]], _coconut.typing.Generic[_coconut_typevar_A_22]):  #429 (line in Coconut source)
    """
    data WithResource res
    -- gives the handler something from the Acquire in the context (see
    --  Resource, in Servant.Server), which is freed once it's done
    """  #434 (line in Coconut source)
    __slots__ = ()  #429 (line in Coconut source)
    _coconut_is_data = True  #429 (line in Coconut source)
    __match_args__ = ('resourceType',)  #429 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #429 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #429 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #429 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #429 (line in Coconut source)
    def __eq__(self, other):  #429 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #429 (line in Coconut source)
    def __hash__(self):  #429 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #429 (line in Coconut source)
    if not TYPE_CHECKING:  #429 (line in Coconut source)
        resourceType: TypeForm[_coconut_typevar_A_22]  #429 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #429 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #429 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #429 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #429 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #429 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #429 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resourceType,) = _coconut.data_field_getters(1)  #429 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #429 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #429 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #429 (line in Coconut source)
        __iter_getitem__ = None  #429 (line in Coconut source)
    clientArgs = 0  #435 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resourceType',))  #435 (line in Coconut source)

class Summary(_coconut.NamedTuple("Summary", [("description", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #438 (line in Coconut source)
    """
    data Summary (sym :: Symbol)
    -- a few words on what a route is for
    """  #442 (line in Coconut source)
    __slots__ = ()  #438 (line in Coconut source)
    _coconut_is_data = True  #438 (line in Coconut source)
    __match_args__ = ('description',)  #438 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #438 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #438 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #438 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #438 (line in Coconut source)
    def __eq__(self, other):  #438 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #438 (line in Coconut source)
    def __hash__(self):  #438 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #438 (line in Coconut source)
    if not TYPE_CHECKING:  #438 (line in Coconut source)
        description: str  #438 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #438 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #438 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #438 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #438 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #438 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (description,) = _coconut.data_field_getters(1)  #438 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #438 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #438 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #438 (line in Coconut source)
        __iter_getitem__ = None  #438 (line in Coconut source)
    serverArgs = 0  #443 (line in Coconut source)
    clientArgs = 0  #444 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('description',))  #444 (line in Coconut source)

class Description(_coconut.NamedTuple("Description", [("description", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]], Modifier):  #447 (line in Coconut source)
    """
    data Description (sym :: Symbol)
    -- more words on what a route is for, or, as one of its modifiers, on what an
    --  argument is: Capture_([Description("Which user")], "id", int)
    """  #452 (line in Coconut source)
    __slots__ = ()  #447 (line in Coconut source)
    _coconut_is_data = True  #447 (line in Coconut source)
    __match_args__ = ('description',)  #447 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #447 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #447 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #447 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #447 (line in Coconut source)
    def __eq__(self, other):  #447 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #447 (line in Coconut source)
    def __hash__(self):  #447 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #447 (line in Coconut source)
    if not TYPE_CHECKING:  #447 (line in Coconut source)
        description: str  #447 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #447 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #447 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #447 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #447 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #447 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (description,) = _coconut.data_field_getters(1)  #447 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #447 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #447 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #447 (line in Coconut source)
        __iter_getitem__ = None  #447 (line in Coconut source)
    serverArgs = 0  #453 (line in Coconut source)
    clientArgs = 0  #454 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('description',))  #454 (line in Coconut source)

class OperationId(_coconut.NamedTuple("OperationId", [("operationId", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #457 (line in Coconut source)
    """
    data OperationId (sym :: Symbol)
    -- a name for a route, which programs that are made from a description of
    --  the API call it
    """  #462 (line in Coconut source)
    __slots__ = ()  #457 (line in Coconut source)
    _coconut_is_data = True  #457 (line in Coconut source)
    __match_args__ = ('operationId',)  #457 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #457 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #457 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #457 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #457 (line in Coconut source)
    def __eq__(self, other):  #457 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #457 (line in Coconut source)
    def __hash__(self):  #457 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #457 (line in Coconut source)
    if not TYPE_CHECKING:  #457 (line in Coconut source)
        operationId: str  #457 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #457 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #457 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #457 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #457 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #457 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (operationId,) = _coconut.data_field_getters(1)  #457 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #457 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #457 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #457 (line in Coconut source)
        __iter_getitem__ = None  #457 (line in Coconut source)
    serverArgs = 0  #463 (line in Coconut source)
    clientArgs = 0  #464 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('operationId',))  #464 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #467 (line in Coconut source)
if TYPE_CHECKING:  #467 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.typing.Tuple['TypeForm[_coconut_typevar_A_23]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #467 (line in Coconut source)
        __match_args__ = ('fragmentType',)  #467 (line in Coconut source)
        def __new__(cls, fragmentType: 'TypeForm[_coconut_typevar_A_23]'):  #467 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #467 (line in Coconut source)
        @_coconut.property  #467 (line in Coconut source)
        def fragmentType(self) -> 'TypeForm[_coconut_typevar_A_23]':  #467 (line in Coconut source)
            raise _coconut.NotImplementedError()  #467 (line in Coconut source)
else:  #467 (line in Coconut source)
    class _coconut_data_fields_Fragment(_coconut.NamedTuple("Fragment", [("fragmentType", 'TypeForm[_coconut_typevar_A_23]')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #467 (line in Coconut source)
        __slots__ = ()  #467 (line in Coconut source)
class Fragment(_coconut_data_fields_Fragment[_coconut_typevar_A_23], Combinator[T.Tuple[()], T.Tuple[()]], _coconut.typing.Generic[_coconut_typevar_A_23]):  #467 (line in Coconut source)
    """
    data Fragment (a :: Type)
    -- what comes after the # in a link. (Browsers don't send it, so it's only
    --  an argument in Servant.Links.)
    """  #472 (line in Coconut source)
    __slots__ = ()  #467 (line in Coconut source)
    _coconut_is_data = True  #467 (line in Coconut source)
    __match_args__ = ('fragmentType',)  #467 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #467 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #467 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #467 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #467 (line in Coconut source)
    def __eq__(self, other):  #467 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #467 (line in Coconut source)
    def __hash__(self):  #467 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #467 (line in Coconut source)
    if not TYPE_CHECKING:  #467 (line in Coconut source)
        fragmentType: TypeForm[_coconut_typevar_A_23]  #467 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #467 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #467 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #467 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #467 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #467 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #467 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fragmentType,) = _coconut.data_field_getters(1)  #467 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #467 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #467 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #467 (line in Coconut source)
        __iter_getitem__ = None  #467 (line in Coconut source)
    serverArgs = 0  #473 (line in Coconut source)
    clientArgs = 0  #474 (line in Coconut source)
    linkArgs = 1  #475 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fragmentType',))  #475 (line in Coconut source)

class WithNamedContext(_coconut.NamedTuple("WithNamedContext", [("contextName", 'str')]), Combinator[T.Tuple[()], T.Tuple[()]]):  #478 (line in Coconut source)
    """
    data WithNamedContext (name :: Symbol) (subContext :: [Type]) subApi
    -- WithNamedContext("admin") / api uses what's in the context's
    --  NamedContext("admin", ...) for the API
    """  #483 (line in Coconut source)
    __slots__ = ()  #478 (line in Coconut source)
    _coconut_is_data = True  #478 (line in Coconut source)
    __match_args__ = ('contextName',)  #478 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #478 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #478 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #478 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #478 (line in Coconut source)
    def __eq__(self, other):  #478 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #478 (line in Coconut source)
    def __hash__(self):  #478 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #478 (line in Coconut source)
    if not TYPE_CHECKING:  #478 (line in Coconut source)
        contextName: str  #478 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #478 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #478 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #478 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #478 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #478 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contextName,) = _coconut.data_field_getters(1)  #478 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #478 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #478 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #478 (line in Coconut source)
        __iter_getitem__ = None  #478 (line in Coconut source)
    serverArgs = 0  #484 (line in Coconut source)
    clientArgs = 0  #485 (line in Coconut source)


    # Authentication:


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contextName',))  #485 (line in Coconut source)

class BasicAuthData(_coconut.NamedTuple("BasicAuthData", [("basicAuthUsername", 'bytes'), ("basicAuthPassword", 'bytes')])):  #491 (line in Coconut source)
    """
    data BasicAuthData = BasicAuthData {basicAuthUsername :: ByteString, basicAuthPassword :: ByteString}
    """  #494 (line in Coconut source)

    __slots__ = ()  #491 (line in Coconut source)
    _coconut_is_data = True  #491 (line in Coconut source)
    __match_args__ = ('basicAuthUsername', 'basicAuthPassword')  #491 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #491 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #491 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #491 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #491 (line in Coconut source)
    def __eq__(self, other):  #491 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #491 (line in Coconut source)
    def __hash__(self):  #491 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #491 (line in Coconut source)
    if not TYPE_CHECKING:  #491 (line in Coconut source)
        basicAuthUsername: bytes  #491 (line in Coconut source)
        basicAuthPassword: bytes  #491 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #491 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #491 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #491 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #491 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (basicAuthUsername, basicAuthPassword,) = _coconut.data_field_getters(2)  #491 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #491 (line in Coconut source)

    def __repr__(self) -> str:  #496 (line in Coconut source)
        return f"BasicAuthData({self.basicAuthUsername!r}, <REDACTED>)"  #496 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('basicAuthUsername', 'basicAuthPassword'))  #496 (line in Coconut source)

_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #499 (line in Coconut source)
if TYPE_CHECKING:  #499 (line in Coconut source)
    class _coconut_data_fields_BasicAuth(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_24]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_24]):  #499 (line in Coconut source)
        __match_args__ = ('realm', 'userType')  #499 (line in Coconut source)
        def __new__(cls,  #499 (line in Coconut source)
            realm: 'str',  #500 (line in Coconut source)
            userType: 'TypeForm[_coconut_typevar_A_24]'):  #501 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #499 (line in Coconut source)
        @_coconut.property  #499 (line in Coconut source)
        def realm(self) -> 'str':  #499 (line in Coconut source)
            raise _coconut.NotImplementedError()  #499 (line in Coconut source)
        @_coconut.property  #499 (line in Coconut source)
        def userType(self) -> 'TypeForm[_coconut_typevar_A_24]':  #499 (line in Coconut source)
            raise _coconut.NotImplementedError()  #499 (line in Coconut source)
else:  #499 (line in Coconut source)
    class _coconut_data_fields_BasicAuth(_coconut.NamedTuple("BasicAuth", [("realm", 'str'), ("userType", 'TypeForm[_coconut_typevar_A_24]')]), _coconut.typing.Generic[_coconut_typevar_A_24]):  #499 (line in Coconut source)
        __slots__ = ()  #499 (line in Coconut source)
class BasicAuth(_coconut_data_fields_BasicAuth[_coconut_typevar_A_24],  #499 (line in Coconut source)
    Combinator[T.Tuple[_coconut_typevar_A_24], T.Tuple[BasicAuthData]], _coconut.typing.Generic[_coconut_typevar_A_24]):  #502 (line in Coconut source)
    """
    data BasicAuth (realm :: Symbol) (userData :: Type)
    -- a name and password, that a BasicAuthCheck in the context turns into a
    --  user. A client has a BasicAuthData as its argument.
    """  #507 (line in Coconut source)


    __slots__ = ()  #499 (line in Coconut source)
    _coconut_is_data = True  #499 (line in Coconut source)
    __match_args__ = ('realm', 'userType')  #499 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #499 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #499 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #499 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #499 (line in Coconut source)
    def __eq__(self, other):  #499 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #499 (line in Coconut source)
    def __hash__(self):  #499 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #499 (line in Coconut source)
    if not TYPE_CHECKING:  #499 (line in Coconut source)
        realm: str  #499 (line in Coconut source)
        userType: TypeForm[_coconut_typevar_A_24]  #499 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #499 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #499 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #499 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #499 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #499 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #499 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (realm, userType,) = _coconut.data_field_getters(2)  #499 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #499 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #499 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #499 (line in Coconut source)
        __iter_getitem__ = None  #499 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('realm', 'userType'))  #499 (line in Coconut source)

_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #510 (line in Coconut source)
if TYPE_CHECKING:  #510 (line in Coconut source)
    class _coconut_data_fields_AuthenticatedRequest(_coconut.typing.Tuple['_coconut_typevar_A_25', '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_25]):  #510 (line in Coconut source)
        __match_args__ = ('authClientData', 'authenticate')  #510 (line in Coconut source)
        def __new__(cls, authClientData: '_coconut_typevar_A_25', authenticate: '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]'):  #510 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #510 (line in Coconut source)
        @_coconut.property  #510 (line in Coconut source)
        def authClientData(self) -> '_coconut_typevar_A_25':  #510 (line in Coconut source)
            raise _coconut.NotImplementedError()  #510 (line in Coconut source)
        @_coconut.property  #510 (line in Coconut source)
        def authenticate(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]':  #510 (line in Coconut source)
            raise _coconut.NotImplementedError()  #510 (line in Coconut source)
else:  #510 (line in Coconut source)
    class _coconut_data_fields_AuthenticatedRequest(_coconut.NamedTuple("AuthenticatedRequest", [("authClientData", '_coconut_typevar_A_25'), ("authenticate", '_coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_25]):  #510 (line in Coconut source)
        __slots__ = ()  #510 (line in Coconut source)
class AuthenticatedRequest(_coconut_data_fields_AuthenticatedRequest[_coconut_typevar_A_25], _coconut.typing.Generic[_coconut_typevar_A_25]):  #510 (line in Coconut source)
    """
    newtype AuthenticatedRequest a = AuthenticatedRequest {unAuthReq :: (AuthClientData a, AuthClientData a -> Request -> Request)}
    -- see mkAuthenticatedRequest
    """  #514 (line in Coconut source)


    __slots__ = ()  #510 (line in Coconut source)
    _coconut_is_data = True  #510 (line in Coconut source)
    __match_args__ = ('authClientData', 'authenticate')  #510 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #510 (line in Coconut source)
    def __eq__(self, other):  #510 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #510 (line in Coconut source)
    def __hash__(self):  #510 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #510 (line in Coconut source)
    if not TYPE_CHECKING:  #510 (line in Coconut source)
        authClientData: _coconut_typevar_A_25  #510 (line in Coconut source)
        authenticate: _coconut.typing.Callable[[_coconut_typevar_A_25, T.Any], T.Any]  #510 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #510 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #510 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #510 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #510 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #510 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #510 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authClientData, authenticate,) = _coconut.data_field_getters(2)  #510 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #510 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authClientData', 'authenticate'))  #510 (line in Coconut source)

_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #517 (line in Coconut source)
if TYPE_CHECKING:  #517 (line in Coconut source)
    class _coconut_data_fields_AuthProtect(_coconut.typing.Tuple['str', 'TypeForm[_coconut_typevar_A_26]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_26]):  #517 (line in Coconut source)
        __match_args__ = ('tag', 'userType')  #517 (line in Coconut source)
        def __new__(cls,  #517 (line in Coconut source)
            tag: 'str',  #518 (line in Coconut source)
            userType: 'TypeForm[_coconut_typevar_A_26]'):  #519 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #517 (line in Coconut source)
        @_coconut.property  #517 (line in Coconut source)
        def tag(self) -> 'str':  #517 (line in Coconut source)
            raise _coconut.NotImplementedError()  #517 (line in Coconut source)
        @_coconut.property  #517 (line in Coconut source)
        def userType(self) -> 'TypeForm[_coconut_typevar_A_26]':  #517 (line in Coconut source)
            raise _coconut.NotImplementedError()  #517 (line in Coconut source)
else:  #517 (line in Coconut source)
    class _coconut_data_fields_AuthProtect(_coconut.NamedTuple("AuthProtect", [("tag", 'str'), ("userType", 'TypeForm[_coconut_typevar_A_26]')]), _coconut.typing.Generic[_coconut_typevar_A_26]):  #517 (line in Coconut source)
        __slots__ = ()  #517 (line in Coconut source)
class AuthProtect(_coconut_data_fields_AuthProtect[_coconut_typevar_A_26],  #517 (line in Coconut source)
    Combinator[T.Tuple[_coconut_typevar_A_26], T.Tuple[AuthenticatedRequest[T.Any]]], _coconut.typing.Generic[_coconut_typevar_A_26]):  #520 (line in Coconut source)
    """
    data AuthProtect (tag :: k)
    -- any other way to turn a request into a user, by an AuthHandler in the
    --  context. A client has an AuthenticatedRequest as its argument.
    """  #525 (line in Coconut source)


    # Endpoints:


    __slots__ = ()  #517 (line in Coconut source)
    _coconut_is_data = True  #517 (line in Coconut source)
    __match_args__ = ('tag', 'userType')  #517 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #517 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #517 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #517 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #517 (line in Coconut source)
    def __eq__(self, other):  #517 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #517 (line in Coconut source)
    def __hash__(self):  #517 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #517 (line in Coconut source)
    if not TYPE_CHECKING:  #517 (line in Coconut source)
        tag: str  #517 (line in Coconut source)
        userType: TypeForm[_coconut_typevar_A_26]  #517 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #517 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #517 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #517 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #517 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #517 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #517 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, userType,) = _coconut.data_field_getters(2)  #517 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #517 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #517 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #517 (line in Coconut source)
        __iter_getitem__ = None  #517 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'userType'))  #517 (line in Coconut source)

_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #531 (line in Coconut source)
if TYPE_CHECKING:  #531 (line in Coconut source)
    class _coconut_data_fields_Verb(_coconut.typing.Tuple['StdMethod', 'int', 'ContentTypes', 'TypeForm[_coconut_typevar_A_27]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_27]):  #531 (line in Coconut source)
        __match_args__ = ('method', 'status', 'contentTypes', 'result')  #531 (line in Coconut source)
        def __new__(cls,  #531 (line in Coconut source)
            method: 'StdMethod',  #532 (line in Coconut source)
            status: 'int',  #533 (line in Coconut source)
            contentTypes: 'ContentTypes',  #534 (line in Coconut source)
            result: 'TypeForm[_coconut_typevar_A_27]'):  #535 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #531 (line in Coconut source)
        @_coconut.property  #531 (line in Coconut source)
        def method(self) -> 'StdMethod':  #531 (line in Coconut source)
            raise _coconut.NotImplementedError()  #531 (line in Coconut source)
        @_coconut.property  #531 (line in Coconut source)
        def status(self) -> 'int':  #531 (line in Coconut source)
            raise _coconut.NotImplementedError()  #531 (line in Coconut source)
        @_coconut.property  #531 (line in Coconut source)
        def contentTypes(self) -> 'ContentTypes':  #531 (line in Coconut source)
            raise _coconut.NotImplementedError()  #531 (line in Coconut source)
        @_coconut.property  #531 (line in Coconut source)
        def result(self) -> 'TypeForm[_coconut_typevar_A_27]':  #531 (line in Coconut source)
            raise _coconut.NotImplementedError()  #531 (line in Coconut source)
else:  #531 (line in Coconut source)
    class _coconut_data_fields_Verb(_coconut.NamedTuple("Verb", [("method", 'StdMethod'), ("status", 'int'), ("contentTypes", 'ContentTypes'), ("result", 'TypeForm[_coconut_typevar_A_27]')]), _coconut.typing.Generic[_coconut_typevar_A_27]):  #531 (line in Coconut source)
        __slots__ = ()  #531 (line in Coconut source)
class Verb(_coconut_data_fields_Verb[_coconut_typevar_A_27],  #531 (line in Coconut source)
    Endpoint[_coconut_typevar_A_27], _coconut.typing.Generic[_coconut_typevar_A_27]):  #536 (line in Coconut source)
    """
    data Verb (method :: k1) (statusCode :: Nat) (contentTypes :: [Type]) (a :: Type)
    -- Get([JSON], User) is Verb(GET(), 200, [JSON], User)
    """  #540 (line in Coconut source)


    __slots__ = ()  #531 (line in Coconut source)
    _coconut_is_data = True  #531 (line in Coconut source)
    __match_args__ = ('method', 'status', 'contentTypes', 'result')  #531 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #531 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #531 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #531 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #531 (line in Coconut source)
    def __eq__(self, other):  #531 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #531 (line in Coconut source)
    def __hash__(self):  #531 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #531 (line in Coconut source)
    if not TYPE_CHECKING:  #531 (line in Coconut source)
        method: StdMethod  #531 (line in Coconut source)
        status: int  #531 (line in Coconut source)
        contentTypes: ContentTypes  #531 (line in Coconut source)
        result: TypeForm[_coconut_typevar_A_27]  #531 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #531 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #531 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #531 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #531 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #531 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #531 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status, contentTypes, result,) = _coconut.data_field_getters(4)  #531 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #531 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #531 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #531 (line in Coconut source)
        __iter_getitem__ = None  #531 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status', 'contentTypes', 'result'))  #531 (line in Coconut source)

_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #549 (line in Coconut source)
class VerbOf(_coconut.NamedTuple("VerbOf", [("method", 'StdMethod'), ("status", 'int')])):  #543 (line in Coconut source)
    """
    What makes a Verb with this method and status: Get([JSON], User). The type
    can be WithHeaders([...], User), and NoContent if there isn't anything.
    """  #547 (line in Coconut source)

    __slots__ = ()  #543 (line in Coconut source)
    _coconut_is_data = True  #543 (line in Coconut source)
    __match_args__ = ('method', 'status')  #543 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #543 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #543 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #543 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #543 (line in Coconut source)
    def __eq__(self, other):  #543 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #543 (line in Coconut source)
    def __hash__(self):  #543 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #543 (line in Coconut source)
    if not TYPE_CHECKING:  #543 (line in Coconut source)
        method: StdMethod  #543 (line in Coconut source)
        status: int  #543 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #543 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #543 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #543 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #543 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #543 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status,) = _coconut.data_field_getters(2)  #543 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #543 (line in Coconut source)

    if TYPE_CHECKING:  #549 (line in Coconut source)
        @_coconut.typing.overload  #549 (line in Coconut source)
        def __call__(self, contentTypes: ContentTypes, result: TypeForm[_coconut_typevar_A_28]) -> Verb[_coconut_typevar_A_28]:  #549 (line in Coconut source)

            # (a type alias isn't a type[A])
            return Verb(  #553 (line in Coconut source)
                self.method, self.status, contentTypes, result)  #554 (line in Coconut source)


        #: type Get = Verb 'GET 200
        @_coconut.typing.overload  #549 (line in Coconut source)
        def __call__(self, contentTypes: ContentTypes, result: T.Any) -> Verb[T.Any]:  #549 (line in Coconut source)

            return Verb(  #553 (line in Coconut source)
                self.method, self.status, contentTypes, result)  #554 (line in Coconut source)



        def __call__(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #549 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #549 (line in Coconut source)
    else:  #549 (line in Coconut source)
        @_coconut_match_params('0 self, contentTypes, result')  #549 (line in Coconut source)
        def __call__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #549 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #549 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #549 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #549 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #549 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #549 (line in Coconut source)
            if not _coconut_match_check_2:  #553 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("contentTypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("result" in _coconut_match_kwargs)):  #553 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #553 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("contentTypes")  #553 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("result")  #553 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_6  #553 (line in Coconut source)
                    _coconut_match_set_name_contentTypes = _coconut_match_temp_7  #553 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_8  #553 (line in Coconut source)
                    if not _coconut_match_kwargs:  #553 (line in Coconut source)
                        _coconut_match_check_2 = True  #553 (line in Coconut source)
                if _coconut_match_check_2:  #553 (line in Coconut source)
                    self = _coconut_match_set_name_self  #553 (line in Coconut source)
                    contentTypes = _coconut_match_set_name_contentTypes  #553 (line in Coconut source)
                    result = _coconut_match_set_name_result  #553 (line in Coconut source)

                    return Verb(  #553 (line in Coconut source)
                        self.method, self.status, contentTypes, result)  #554 (line in Coconut source)




            if _coconut_match_check_2 is False:  #549 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __call__[A]', _coconut_match_args, _coconut_match_kwargs)  #549 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status'))  #553 (line in Coconut source)

Get = VerbOf(GET(), 200)  #559 (line in Coconut source)
#: type Post = Verb 'POST 200
Post = VerbOf(POST(), 200)  #561 (line in Coconut source)
#: type Put = Verb 'PUT 200
Put = VerbOf(PUT(), 200)  #563 (line in Coconut source)
#: type Delete = Verb 'DELETE 200
Delete = VerbOf(DELETE(), 200)  #565 (line in Coconut source)
#: type Patch = Verb 'PATCH 200
Patch = VerbOf(PATCH(), 200)  #567 (line in Coconut source)
#: type PostCreated = Verb 'POST 201
PostCreated = VerbOf(POST(), 201)  #569 (line in Coconut source)
#: type PutCreated = Verb 'PUT 201
PutCreated = VerbOf(PUT(), 201)  #571 (line in Coconut source)
#: type GetAccepted = Verb 'GET 202
GetAccepted = VerbOf(GET(), 202)  #573 (line in Coconut source)
#: type PostAccepted = Verb 'POST 202
PostAccepted = VerbOf(POST(), 202)  #575 (line in Coconut source)
#: type DeleteAccepted = Verb 'DELETE 202
DeleteAccepted = VerbOf(DELETE(), 202)  #577 (line in Coconut source)
#: type PatchAccepted = Verb 'PATCH 202
PatchAccepted = VerbOf(PATCH(), 202)  #579 (line in Coconut source)
#: type PutAccepted = Verb 'PUT 202
PutAccepted = VerbOf(PUT(), 202)  #581 (line in Coconut source)
#: type GetNonAuthoritative = Verb 'GET 203
GetNonAuthoritative = VerbOf(GET(), 203)  #583 (line in Coconut source)
#: type PostNonAuthoritative = Verb 'POST 203
PostNonAuthoritative = VerbOf(POST(), 203)  #585 (line in Coconut source)
#: type DeleteNonAuthoritative = Verb 'DELETE 203
DeleteNonAuthoritative = VerbOf(DELETE(), 203)  #587 (line in Coconut source)
#: type PatchNonAuthoritative = Verb 'PATCH 203
PatchNonAuthoritative = VerbOf(PATCH(), 203)  #589 (line in Coconut source)
#: type PutNonAuthoritative = Verb 'PUT 203
PutNonAuthoritative = VerbOf(PUT(), 203)  #591 (line in Coconut source)
#: type GetResetContent = Verb 'GET 205
GetResetContent = VerbOf(GET(), 205)  #593 (line in Coconut source)
#: type PostResetContent = Verb 'POST 205
PostResetContent = VerbOf(POST(), 205)  #595 (line in Coconut source)
#: type GetPartialContent = Verb 'GET 206
GetPartialContent = VerbOf(GET(), 206)  #597 (line in Coconut source)


class NoContentVerb(_coconut.NamedTuple("NoContentVerb", [("method", 'StdMethod')]), Endpoint[NoContent]):  #600 (line in Coconut source)
    """
    data NoContentVerb (method :: k1)
    -- a status of 204, and no body, whatever the request accepts
    """  #604 (line in Coconut source)


    #: type GetNoContent = NoContentVerb 'GET
    __slots__ = ()  #600 (line in Coconut source)
    _coconut_is_data = True  #600 (line in Coconut source)
    __match_args__ = ('method',)  #600 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #600 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #600 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #600 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #600 (line in Coconut source)
    def __eq__(self, other):  #600 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #600 (line in Coconut source)
    def __hash__(self):  #600 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #600 (line in Coconut source)
    if not TYPE_CHECKING:  #600 (line in Coconut source)
        method: StdMethod  #600 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #600 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #600 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #600 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #600 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #600 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method,) = _coconut.data_field_getters(1)  #600 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #600 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #600 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #600 (line in Coconut source)
        __iter_getitem__ = None  #600 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method',))  #600 (line in Coconut source)

GetNoContent = NoContentVerb(GET())  #608 (line in Coconut source)
#: type PostNoContent = NoContentVerb 'POST
PostNoContent = NoContentVerb(POST())  #610 (line in Coconut source)
#: type DeleteNoContent = NoContentVerb 'DELETE
DeleteNoContent = NoContentVerb(DELETE())  #612 (line in Coconut source)
#: type PatchNoContent = NoContentVerb 'PATCH
PatchNoContent = NoContentVerb(PATCH())  #614 (line in Coconut source)
#: type PutNoContent = NoContentVerb 'PUT
PutNoContent = NoContentVerb(PUT())  #616 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #619 (line in Coconut source)
if TYPE_CHECKING:  #619 (line in Coconut source)
    class _coconut_data_fields_WithStatus(_coconut.typing.Tuple['int', '_coconut_typevar_A_29'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_29]):  #619 (line in Coconut source)
        __match_args__ = ('status', 'result')  #619 (line in Coconut source)
        def __new__(cls, status: 'int', result: '_coconut_typevar_A_29'):  #619 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #619 (line in Coconut source)
        @_coconut.property  #619 (line in Coconut source)
        def status(self) -> 'int':  #619 (line in Coconut source)
            raise _coconut.NotImplementedError()  #619 (line in Coconut source)
        @_coconut.property  #619 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_29':  #619 (line in Coconut source)
            raise _coconut.NotImplementedError()  #619 (line in Coconut source)
else:  #619 (line in Coconut source)
    class _coconut_data_fields_WithStatus(_coconut.NamedTuple("WithStatus", [("status", 'int'), ("result", '_coconut_typevar_A_29')]), _coconut.typing.Generic[_coconut_typevar_A_29]):  #619 (line in Coconut source)
        __slots__ = ()  #619 (line in Coconut source)
class WithStatus(_coconut_data_fields_WithStatus[_coconut_typevar_A_29], _coconut.typing.Generic[_coconut_typevar_A_29]):  #619 (line in Coconut source)
    """
    newtype WithStatus (k :: Nat) a = WithStatus a
    -- a UVerb's result: one of its statuses, and a value of that one's type
    """  #623 (line in Coconut source)


    __slots__ = ()  #619 (line in Coconut source)
    _coconut_is_data = True  #619 (line in Coconut source)
    __match_args__ = ('status', 'result')  #619 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #619 (line in Coconut source)
    def __eq__(self, other):  #619 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #619 (line in Coconut source)
    def __hash__(self):  #619 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #619 (line in Coconut source)
    if not TYPE_CHECKING:  #619 (line in Coconut source)
        status: int  #619 (line in Coconut source)
        result: _coconut_typevar_A_29  #619 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #619 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #619 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #619 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #619 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #619 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #619 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, result,) = _coconut.data_field_getters(2)  #619 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #619 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'result'))  #619 (line in Coconut source)

class UVerb(_coconut.NamedTuple("UVerb", [("method", 'StdMethod'), ("contentTypes", 'ContentTypes'), ("results", 'T.Mapping[int, T.Any]')]),  #626 (line in Coconut source)
    Endpoint[WithStatus[T.Any]]):  #630 (line in Coconut source)
    """
    data UVerb (method :: StdMethod) (contentTypes :: [Type]) (as :: [Type])
    -- results of several types, one for each status:
    --  UVerb(GET(), [JSON], {200: User, 303: WithHeaders([...], NoContent), 404: str}),
    --  whose handler ends with WithStatus(200, user)
    """  #636 (line in Coconut source)


    __slots__ = ()  #626 (line in Coconut source)
    _coconut_is_data = True  #626 (line in Coconut source)
    __match_args__ = ('method', 'contentTypes', 'results')  #626 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #626 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #626 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #626 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #626 (line in Coconut source)
    def __eq__(self, other):  #626 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #626 (line in Coconut source)
    def __hash__(self):  #626 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #626 (line in Coconut source)
    if not TYPE_CHECKING:  #626 (line in Coconut source)
        method: StdMethod  #626 (line in Coconut source)
        contentTypes: ContentTypes  #626 (line in Coconut source)
        results: T.Mapping[int, T.Any]  #626 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #626 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #626 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #626 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #626 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #626 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, contentTypes, results,) = _coconut.data_field_getters(3)  #626 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #626 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #626 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #626 (line in Coconut source)
        __iter_getitem__ = None  #626 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'contentTypes', 'results'))  #626 (line in Coconut source)

class Raw(_coconut.collections.namedtuple("Raw", ()), Api[Application, T.Callable[[T.Any,], ClientM[Response[bytes]]]]):  #639 (line in Coconut source)
    """
    data Raw
    -- any application of Network.Wai. The path that it's given is what's left
    --  of it. A client has the method as an argument.
    """  #644 (line in Coconut source)


    __slots__ = ()  #639 (line in Coconut source)
    _coconut_is_data = True  #639 (line in Coconut source)
    __match_args__ = ()  #639 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #639 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #639 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #639 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #639 (line in Coconut source)
    def __eq__(self, other):  #639 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #639 (line in Coconut source)
    def __hash__(self):  #639 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #639 (line in Coconut source)
    if not TYPE_CHECKING:  #639 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #639 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #639 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #639 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #639 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #639 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #639 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #639 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #639 (line in Coconut source)
        __iter_getitem__ = None  #639 (line in Coconut source)

class EmptyAPI(_coconut.collections.namedtuple("EmptyAPI", ()), Api[T.Any, T.Any]):  #647 (line in Coconut source)
    """
    data EmptyAPI = EmptyAPI
    -- an API that there isn't anything in
    """  #651 (line in Coconut source)


    __slots__ = ()  #647 (line in Coconut source)
    _coconut_is_data = True  #647 (line in Coconut source)
    __match_args__ = ()  #647 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #647 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #647 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #647 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #647 (line in Coconut source)
    def __eq__(self, other):  #647 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #647 (line in Coconut source)
    def __hash__(self):  #647 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #647 (line in Coconut source)
    if not TYPE_CHECKING:  #647 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #647 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #647 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #647 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #647 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #647 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #647 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #647 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #647 (line in Coconut source)
        __iter_getitem__ = None  #647 (line in Coconut source)

class NamedRoutes(_coconut.NamedTuple("NamedRoutes", [("routes", 'T.Any')]), Api[T.Any, T.Any]):  #654 (line in Coconut source)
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
    """  #671 (line in Coconut source)

    __slots__ = ()  #654 (line in Coconut source)
    _coconut_is_data = True  #654 (line in Coconut source)
    __match_args__ = ('routes',)  #654 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #654 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #654 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #654 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #654 (line in Coconut source)
    def __eq__(self, other):  #654 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #654 (line in Coconut source)
    def __hash__(self):  #654 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #654 (line in Coconut source)
    if not TYPE_CHECKING:  #654 (line in Coconut source)
        routes: T.Any  #654 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #654 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #654 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #654 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #654 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #654 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (routes,) = _coconut.data_field_getters(1)  #654 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #654 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #654 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #654 (line in Coconut source)
        __iter_getitem__ = None  #654 (line in Coconut source)

    def named(self) -> T.Dict[str, Api[T.Any, T.Any]]:  #673 (line in Coconut source)
        """The routes, by name, in the order that they were written in."""  #674 (line in Coconut source)
        return {name: x for name, x in vars(self.routes).items() if (_coconut.isinstance)(x, Api)}  #675 (line in Coconut source)


    # Streams:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('routes',))  #675 (line in Coconut source)

_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #681 (line in Coconut source)
if TYPE_CHECKING:  #681 (line in Coconut source)
    class _coconut_data_fields_StreamOf(_coconut.typing.Tuple['StdMethod', 'int', 'T.Any', 'T.Type[Accept]', 'TypeForm[_coconut_typevar_A_30]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_30]):  #681 (line in Coconut source)
        __match_args__ = ('method', 'status', 'framing', 'contentType', 'result')  #681 (line in Coconut source)
        def __new__(cls,  #681 (line in Coconut source)
            method: 'StdMethod',  #682 (line in Coconut source)
            status: 'int',  #683 (line in Coconut source)
            framing: 'T.Any',  #684 (line in Coconut source)
            contentType: 'T.Type[Accept]',  #685 (line in Coconut source)
            result: 'TypeForm[_coconut_typevar_A_30]'):  #686 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #681 (line in Coconut source)
        @_coconut.property  #681 (line in Coconut source)
        def method(self) -> 'StdMethod':  #681 (line in Coconut source)
            raise _coconut.NotImplementedError()  #681 (line in Coconut source)
        @_coconut.property  #681 (line in Coconut source)
        def status(self) -> 'int':  #681 (line in Coconut source)
            raise _coconut.NotImplementedError()  #681 (line in Coconut source)
        @_coconut.property  #681 (line in Coconut source)
        def framing(self) -> 'T.Any':  #681 (line in Coconut source)
            raise _coconut.NotImplementedError()  #681 (line in Coconut source)
        @_coconut.property  #681 (line in Coconut source)
        def contentType(self) -> 'T.Type[Accept]':  #681 (line in Coconut source)
            raise _coconut.NotImplementedError()  #681 (line in Coconut source)
        @_coconut.property  #681 (line in Coconut source)
        def result(self) -> 'TypeForm[_coconut_typevar_A_30]':  #681 (line in Coconut source)
            raise _coconut.NotImplementedError()  #681 (line in Coconut source)
else:  #681 (line in Coconut source)
    class _coconut_data_fields_StreamOf(_coconut.NamedTuple("StreamOf", [("method", 'StdMethod'), ("status", 'int'), ("framing", 'T.Any'), ("contentType", 'T.Type[Accept]'), ("result", 'TypeForm[_coconut_typevar_A_30]')]), _coconut.typing.Generic[_coconut_typevar_A_30]):  #681 (line in Coconut source)
        __slots__ = ()  #681 (line in Coconut source)
class StreamOf(_coconut_data_fields_StreamOf[_coconut_typevar_A_30],  #681 (line in Coconut source)
    Endpoint[ConduitT[T.Any, _coconut_typevar_A_30, T.Any]], _coconut.typing.Generic[_coconut_typevar_A_30]):  #687 (line in Coconut source)
    """
    data Stream (method :: k1) (status :: Nat) (framing :: Type) (contentType :: Type) (a :: Type)
    """  #690 (line in Coconut source)


    __slots__ = ()  #681 (line in Coconut source)
    _coconut_is_data = True  #681 (line in Coconut source)
    __match_args__ = ('method', 'status', 'framing', 'contentType', 'result')  #681 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #681 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #681 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #681 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #681 (line in Coconut source)
    def __eq__(self, other):  #681 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #681 (line in Coconut source)
    def __hash__(self):  #681 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #681 (line in Coconut source)
    if not TYPE_CHECKING:  #681 (line in Coconut source)
        method: StdMethod  #681 (line in Coconut source)
        status: int  #681 (line in Coconut source)
        framing: T.Any  #681 (line in Coconut source)
        contentType: T.Type[Accept]  #681 (line in Coconut source)
        result: TypeForm[_coconut_typevar_A_30]  #681 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #681 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #681 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #681 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #681 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #681 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #681 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, status, framing, contentType, result,) = _coconut.data_field_getters(5)  #681 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #681 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #681 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #681 (line in Coconut source)
        __iter_getitem__ = None  #681 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'status', 'framing', 'contentType', 'result'))  #681 (line in Coconut source)

_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #693 (line in Coconut source)

def Stream(  #693 (line in Coconut source)
    method: StdMethod,  #694 (line in Coconut source)
    status: int,  #695 (line in Coconut source)
    framing: T.Any,  #696 (line in Coconut source)
    contentType: T.Type[Accept],  #697 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_31]  #698 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_31]:  #699 (line in Coconut source)
    """
    data Stream (method :: k1) (status :: Nat) (framing :: Type) (contentType :: Type) (a :: Type)
    -- values that are sent as they're made, by a conduit (or from any iterable):
    --  see Servant.API.Stream
    """  #704 (line in Coconut source)
    return StreamOf(method, status, framing, contentType, tp)  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Stream)  #693 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #708 (line in Coconut source)

def StreamGet(  #708 (line in Coconut source)
    framing: T.Any,  #709 (line in Coconut source)
    contentType: T.Type[Accept],  #710 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_32]  #711 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_32]:  #712 (line in Coconut source)
    """
    type StreamGet = Stream 'GET 200
    -- StreamGet(NewlineFraming, JSON, User)
    """  #716 (line in Coconut source)
    return StreamOf(GET(), 200, framing, contentType, tp)  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(StreamGet)  #708 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #720 (line in Coconut source)

def StreamPost(  #720 (line in Coconut source)
    framing: T.Any,  #721 (line in Coconut source)
    contentType: T.Type[Accept],  #722 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_33]  #723 (line in Coconut source)
    ) -> StreamOf[_coconut_typevar_A_33]:  #724 (line in Coconut source)
    """
    type StreamPost = Stream 'POST 200
    """  #727 (line in Coconut source)
    return StreamOf(POST(), 200, framing, contentType, tp)  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(StreamPost)  #720 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #731 (line in Coconut source)
if TYPE_CHECKING:  #731 (line in Coconut source)
    class _coconut_data_fields_StreamBody(_coconut.typing.Tuple['T.Any', 'T.Type[Accept]', 'T.Type[_coconut_typevar_A_34]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_34]):  #731 (line in Coconut source)
        __match_args__ = ('framing', 'contentType', 'bodyType')  #731 (line in Coconut source)
        def __new__(cls,  #731 (line in Coconut source)
            framing: 'T.Any',  #732 (line in Coconut source)
            contentType: 'T.Type[Accept]',  #733 (line in Coconut source)
            bodyType: 'T.Type[_coconut_typevar_A_34]'):  #734 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #731 (line in Coconut source)
        @_coconut.property  #731 (line in Coconut source)
        def framing(self) -> 'T.Any':  #731 (line in Coconut source)
            raise _coconut.NotImplementedError()  #731 (line in Coconut source)
        @_coconut.property  #731 (line in Coconut source)
        def contentType(self) -> 'T.Type[Accept]':  #731 (line in Coconut source)
            raise _coconut.NotImplementedError()  #731 (line in Coconut source)
        @_coconut.property  #731 (line in Coconut source)
        def bodyType(self) -> 'T.Type[_coconut_typevar_A_34]':  #731 (line in Coconut source)
            raise _coconut.NotImplementedError()  #731 (line in Coconut source)
else:  #731 (line in Coconut source)
    class _coconut_data_fields_StreamBody(_coconut.NamedTuple("StreamBody", [("framing", 'T.Any'), ("contentType", 'T.Type[Accept]'), ("bodyType", 'T.Type[_coconut_typevar_A_34]')]), _coconut.typing.Generic[_coconut_typevar_A_34]):  #731 (line in Coconut source)
        __slots__ = ()  #731 (line in Coconut source)
class StreamBody(_coconut_data_fields_StreamBody[_coconut_typevar_A_34],  #731 (line in Coconut source)
    Combinator[  #735 (line in Coconut source)
    T.Tuple[ConduitT[T.Any, _coconut_typevar_A_34, T.Any]], T.Tuple[ConduitT[T.Any, _coconut_typevar_A_34, T.Any]]], _coconut.typing.Generic[_coconut_typevar_A_34]):  #736 (line in Coconut source)
    """
    data StreamBody' (mods :: [Type]) (framing :: Type) (contentType :: Type) (a :: Type)
    -- a body that's read as it arrives, which is a conduit
    """  #741 (line in Coconut source)


    # What there is in an API:


    __slots__ = ()  #731 (line in Coconut source)
    _coconut_is_data = True  #731 (line in Coconut source)
    __match_args__ = ('framing', 'contentType', 'bodyType')  #731 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #731 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #731 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #731 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #731 (line in Coconut source)
    def __eq__(self, other):  #731 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #731 (line in Coconut source)
    def __hash__(self):  #731 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #731 (line in Coconut source)
    if not TYPE_CHECKING:  #731 (line in Coconut source)
        framing: T.Any  #731 (line in Coconut source)
        contentType: T.Type[Accept]  #731 (line in Coconut source)
        bodyType: T.Type[_coconut_typevar_A_34]  #731 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #731 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #731 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #731 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #731 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #731 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #731 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (framing, contentType, bodyType,) = _coconut.data_field_getters(3)  #731 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #731 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #731 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #731 (line in Coconut source)
        __iter_getitem__ = None  #731 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('framing', 'contentType', 'bodyType'))  #731 (line in Coconut source)

class Route(_coconut.NamedTuple("Route", [("parts", 'T.Tuple[T.Any, ...]'), ("endpoint", 'Api[T.Any, T.Any]'), ("handle", '_coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...]], T.Any]')])):  #747 (line in Coconut source)
    """
    One way through an API: what there is along it, what's at the end, and how
    to find what handles it in the API's server, given all of its arguments.
    """  #755 (line in Coconut source)


    __slots__ = ()  #747 (line in Coconut source)
    _coconut_is_data = True  #747 (line in Coconut source)
    __match_args__ = ('parts', 'endpoint', 'handle')  #747 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #747 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #747 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #747 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #747 (line in Coconut source)
    def __eq__(self, other):  #747 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #747 (line in Coconut source)
    def __hash__(self):  #747 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #747 (line in Coconut source)
    if not TYPE_CHECKING:  #747 (line in Coconut source)
        parts: T.Tuple[T.Any, ...]  #747 (line in Coconut source)
        endpoint: Api[T.Any, T.Any]  #747 (line in Coconut source)
        handle: _coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...]], T.Any]  #747 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #747 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #747 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #747 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #747 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #747 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts, endpoint, handle,) = _coconut.data_field_getters(3)  #747 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #747 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts', 'endpoint', 'handle'))  #747 (line in Coconut source)

def countArgs(parts: T.Tuple[T.Any, ...], kind: str) -> int:  #758 (line in Coconut source)
    """
    How many arguments some parts have, of a kind that's "serverArgs",
    "clientArgs", or "linkArgs".
    """  #762 (line in Coconut source)
    return sum((0 if (_coconut.isinstance)(part, str) else getattr(part, kind) for part in parts))  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countArgs)  #758 (line in Coconut source)


@_coconut_tco  #766 (line in Coconut source)
def _through(route: Route, choose: _coconut.typing.Callable[[T.Any], T.Any]) -> Route:  #766 (line in Coconut source)
    """A route of one of an API's parts, whose server is chosen from the whole one."""  #767 (line in Coconut source)
    return _coconut_tail_call_of(route._replace)(handle=lambda server, args: route.handle(choose(server), args))  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #766 (line in Coconut source)


@_coconut_tco  #771 (line in Coconut source)
def _after_parts(parts: T.Tuple[T.Any, ...], n: int, route: Route) -> Route:  #771 (line in Coconut source)
    """A route that has n arguments before it, for some parts, which its server is a function of."""  #772 (line in Coconut source)
    return _coconut_tail_call_of(route._replace)(  #773 (line in Coconut source)
        parts=(*parts, *route.parts),  #774 (line in Coconut source)
        handle=lambda server, args: route.handle(  #775 (line in Coconut source)
            server(*args[:n]) if n else server, args[n:]))  #776 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_parts)  #771 (line in Coconut source)


if TYPE_CHECKING:  #781 (line in Coconut source)
    def routesOf(api: Api[T.Any, T.Any]) -> T.List[Route]:  #781 (line in Coconut source)
        """
    routesOf :: API -> [Route]
    -- all of an API's routes, in order. Anything that works from an API can be
    --  made from these.
    """  #781 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #789 (line in Coconut source)
            apis = api.apis  #788 (line in Coconut source)
            return [_through(route, _coconut.operator.itemgetter((i))) for i, api in enumerate(apis) for route in routesOf(api)]  #789 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #791 (line in Coconut source)
            _coconut_case_api_0 = api  #791 (line in Coconut source)
            return [  #792 (line in Coconut source)
                _through(route, _coconut_complex_partial(getattr, {1: name}, 2, ()))  #793 (line in Coconut source)
                for name, inner in _coconut_case_api_0.named().items()  #794 (line in Coconut source)
                for route in routesOf(inner)]  #795 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #797 (line in Coconut source)
        if _coconut.isinstance(api, Under) and _coconut.is_instance(api.api, _coconut_case_instance_0) and _coconut.bool():  #797 (line in Coconut source)
            _coconut_case_parts_0 = api.path  #798 (line in Coconut source)
            _coconut_case_end_0 = api.api  #798 (line in Coconut source)
            return [Route(_coconut_case_parts_0, _coconut_case_end_0, lambda server, args: server(*args)),]  #798 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #800 (line in Coconut source)
            _coconut_case_api_1 = _coconut_sentinel  #800 (line in Coconut source)
            _coconut_case_parts_1 = api.path  #801 (line in Coconut source)
            return [_after_parts(_coconut_case_parts_1, countArgs(_coconut_case_parts_1, "serverArgs"), route)  #801 (line in Coconut source)
                for route in routesOf(_coconut_case_api_1)]  #802 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #804 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_1):  #804 (line in Coconut source)
            _coconut_case_end_1 = api  #804 (line in Coconut source)
            return [Route((), _coconut_case_end_1, lambda server, _: server()),]  #804 (line in Coconut source)
        if _coconut.isinstance(api, EmptyAPI):  #805 (line in Coconut source)
            return []  #805 (line in Coconut source)
        _coconut_case_end_2 = api  #806 (line in Coconut source)
        return [Route((), _coconut_case_end_2, lambda server, _: server),]  #806 (line in Coconut source)


else:  #781 (line in Coconut source)
    @_coconut_match_params('0 api', {"api": 'Api[T.Any, T.Any]', "return": 'T.List[Route]'})  #781 (line in Coconut source)
    def routesOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #781 (line in Coconut source)
        """
    routesOf :: API -> [Route]
    -- all of an API's routes, in order. Anything that works from an API can be
    --  made from these.
    """  #781 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #781 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #781 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #781 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #781 (line in Coconut source)
        if not _coconut_match_check_3:  #788 (line in Coconut source)
            if _coconut_match_args_len == 1:  #788 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #788 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Several):  #788 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Several, 'Several', 1)  #788 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #788 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_10[0]  #788 (line in Coconut source)
                        if not _coconut_match_kwargs:  #788 (line in Coconut source)
                            _coconut_match_check_3 = True  #788 (line in Coconut source)
            if _coconut_match_check_3:  #788 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #788 (line in Coconut source)

                return [_through(route, _coconut.operator.itemgetter((i))) for i, api in enumerate(apis) for route in routesOf(api)]  #789 (line in Coconut source)

        if not _coconut_match_check_3:  #791 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #791 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)):  #791 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #791 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, NamedRoutes):  #791 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_11  #791 (line in Coconut source)
                    if not _coconut_match_kwargs:  #791 (line in Coconut source)
                        _coconut_match_check_3 = True  #791 (line in Coconut source)
            if _coconut_match_check_3:  #791 (line in Coconut source)
                api = _coconut_match_set_name_api  #791 (line in Coconut source)

                return [_through(route, _coconut_complex_partial(getattr, {1: name}, 2, ()))  #793 (line in Coconut source)
                    for name, inner in api.named().items()  #794 (line in Coconut source)
                    for route in routesOf(inner)]  #795 (line in Coconut source)

        if not _coconut_match_check_3:  #797 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #797 (line in Coconut source)
            if _coconut_match_args_len == 1:  #797 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #797 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Under):  #797 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Under, 'Under', 2)  #797 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #797 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_13[0]  #797 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_13[1], Endpoint):  #797 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_13[1]  #797 (line in Coconut source)
                            if not _coconut_match_kwargs:  #797 (line in Coconut source)
                                _coconut_match_check_3 = True  #797 (line in Coconut source)
            if _coconut_match_check_3:  #797 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #797 (line in Coconut source)
                end = _coconut_match_set_name_end  #797 (line in Coconut source)

                return [Route(parts, end, lambda server, args: server(*args)),]  #798 (line in Coconut source)

        if not _coconut_match_check_3:  #800 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #800 (line in Coconut source)
            if _coconut_match_args_len == 1:  #800 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #800 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Under):  #800 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Under, 'Under', 2)  #800 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #800 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_15[0]  #800 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_15[1]  #800 (line in Coconut source)
                        if not _coconut_match_kwargs:  #800 (line in Coconut source)
                            _coconut_match_check_3 = True  #800 (line in Coconut source)
            if _coconut_match_check_3:  #800 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #800 (line in Coconut source)
                api = _coconut_match_set_name_api  #800 (line in Coconut source)

                return [_after_parts(parts, countArgs(parts, "serverArgs"), route)  #801 (line in Coconut source)
                    for route in routesOf(api)]  #802 (line in Coconut source)

        if not _coconut_match_check_3:  #804 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #804 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #804 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #804 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_16, Endpoint):  #804 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_16  #804 (line in Coconut source)
                    if not _coconut_match_kwargs:  #804 (line in Coconut source)
                        _coconut_match_check_3 = True  #804 (line in Coconut source)
            if _coconut_match_check_3:  #804 (line in Coconut source)
                end = _coconut_match_set_name_end  #804 (line in Coconut source)

                return [Route((), end, lambda server, _: server()),]  #804 (line in Coconut source)

        if not _coconut_match_check_3:  #805 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #805 (line in Coconut source)
            if _coconut_match_args_len == 1:  #805 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #805 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, EmptyAPI):  #805 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, EmptyAPI, 'EmptyAPI', 0)  #805 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #805 (line in Coconut source)
                        if not _coconut_match_kwargs:  #805 (line in Coconut source)
                            _coconut_match_check_3 = True  #805 (line in Coconut source)
            if _coconut_match_check_3:  #805 (line in Coconut source)

                return []  #805 (line in Coconut source)

        if not _coconut_match_check_3:  #806 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #806 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)):  #806 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #806 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_19  #806 (line in Coconut source)
                if not _coconut_match_kwargs:  #806 (line in Coconut source)
                    _coconut_match_check_3 = True  #806 (line in Coconut source)
            if _coconut_match_check_3:  #806 (line in Coconut source)
                end = _coconut_match_set_name_end  #806 (line in Coconut source)

                return [Route((), end, lambda server, _: server),]  #806 (line in Coconut source)



        if _coconut_match_check_3 is False:  #781 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def routesOf', _coconut_match_args, _coconut_match_kwargs)  #781 (line in Coconut source)




if TYPE_CHECKING:  #809 (line in Coconut source)
    @_coconut_tco  #809 (line in Coconut source)
    def eachRoute(api: Api[T.Any, T.Any], state: T.Any, kind: str, always: bool, supply: _coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...], T.Any], T.Any], finish: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #809 (line in Coconut source)
        """
    What an API's client is, or all its links: whatever finish makes at the end
    of each route, from a state that supply(part, args, state) has been through
    for each part. A path with arguments (or any that has an endpoint after it,
    if always) is a function of them.
    """  #809 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #824 (line in Coconut source)
            apis = api.apis  #824 (line in Coconut source)
            return tuple((eachRoute(api, state, kind, always, supply, finish) for api in apis))  #825 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #827 (line in Coconut source)
            _coconut_case_api_2 = api  #833 (line in Coconut source)
            return _types.SimpleNamespace(**{  #833 (line in Coconut source)
                name: eachRoute(inner, state, kind, always, supply, finish)  #834 (line in Coconut source)
                for name, inner in _coconut_case_api_2.named().items()})  #835 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #837 (line in Coconut source)
            parts = api.path  #837 (line in Coconut source)
            _coconut_case_api_3 = api.api  #837 (line in Coconut source)
            ends = (_coconut.isinstance)(_coconut_case_api_3, Endpoint)  #838 (line in Coconut source)
            after = lambda args: _after(parts, _checked(parts, kind, args), state, kind, supply)  #839 (line in Coconut source)
            rest = lambda args: finish(_coconut_case_api_3, after(args)) if ends else eachRoute(  #840 (line in Coconut source)
                _coconut_case_api_3, after(args), kind, always, supply, finish)  #841 (line in Coconut source)
            return (  #843 (line in Coconut source)
                (lambda *args: rest(args))  #844 (line in Coconut source)
                if countArgs(parts, kind) or (ends and always)  #845 (line in Coconut source)
                else rest(()))  #846 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #848 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_2):  #849 (line in Coconut source)
            _coconut_case_end_3 = api  #849 (line in Coconut source)
            return ((lambda: finish(_coconut_case_end_3, state)) if always else finish(_coconut_case_end_3, state))  #849 (line in Coconut source)
        _coconut_case_end_4 = api  #851 (line in Coconut source)
        return finish(_coconut_case_end_4, state)  #851 (line in Coconut source)


else:  #809 (line in Coconut source)
    @_coconut_tco  #809 (line in Coconut source)
    @_coconut_match_params('0 api, state, kind, always, supply, finish', {"api": 'Api[T.Any, T.Any]', "state": 'T.Any', "kind": 'str', "always": 'bool', "supply": '_coconut.typing.Callable[[T.Any, T.Tuple[T.Any, ...], T.Any], T.Any]', "finish": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "return": 'T.Any'})  #809 (line in Coconut source)
    def eachRoute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #809 (line in Coconut source)
        """
    What an API's client is, or all its links: whatever finish makes at the end
    of each route, from a state that supply(part, args, state) has been through
    for each part. A path with arguments (or any that has an endpoint after it,
    if always) is a function of them.
    """  #809 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #809 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #809 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #809 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #809 (line in Coconut source)
        if not _coconut_match_check_4:  #824 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #824 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #824 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #824 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #824 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #824 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #824 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #824 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #824 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Several):  #824 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_20, Several, 'Several', 1)  #824 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_21  #824 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_22  #824 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_23  #824 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_24  #824 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_25  #824 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #824 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_26[0]  #824 (line in Coconut source)
                        if not _coconut_match_kwargs:  #824 (line in Coconut source)
                            _coconut_match_check_4 = True  #824 (line in Coconut source)
            if _coconut_match_check_4:  #824 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #824 (line in Coconut source)
                state = _coconut_match_set_name_state  #824 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #824 (line in Coconut source)
                always = _coconut_match_set_name_always  #824 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #824 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #824 (line in Coconut source)

                return tuple((eachRoute(api, state, kind, always, supply, finish) for api in apis))  #825 (line in Coconut source)

        if not _coconut_match_check_4:  #826 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #826 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len <= 6) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #826 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #826 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #826 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #826 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #826 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #826 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #826 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_27, NamedRoutes):  #826 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_27  #826 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_28  #826 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_29  #826 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_30  #826 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_31  #826 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_32  #826 (line in Coconut source)
                    if not _coconut_match_kwargs:  #826 (line in Coconut source)
                        _coconut_match_check_4 = True  #826 (line in Coconut source)
            if _coconut_match_check_4:  #826 (line in Coconut source)
                api = _coconut_match_set_name_api  #826 (line in Coconut source)
                state = _coconut_match_set_name_state  #826 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #826 (line in Coconut source)
                always = _coconut_match_set_name_always  #826 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #826 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #826 (line in Coconut source)

                return _coconut_tail_call_of(_types.SimpleNamespace)(**{  #833 (line in Coconut source)
                    name: eachRoute(inner, state, kind, always, supply, finish)  #834 (line in Coconut source)
                    for name, inner in api.named().items()})  #835 (line in Coconut source)

        if not _coconut_match_check_4:  #837 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #837 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("always" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #837 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #837 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #837 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #837 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("always")  #837 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #837 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #837 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Under):  #837 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_33, Under, 'Under', 2)  #837 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_34  #837 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_35  #837 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_temp_36  #837 (line in Coconut source)
                    _coconut_match_set_name_supply = _coconut_match_temp_37  #837 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_38  #837 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #837 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_39[0]  #837 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_39[1]  #837 (line in Coconut source)
                        if not _coconut_match_kwargs:  #837 (line in Coconut source)
                            _coconut_match_check_4 = True  #837 (line in Coconut source)
            if _coconut_match_check_4:  #837 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #837 (line in Coconut source)
                api = _coconut_match_set_name_api  #837 (line in Coconut source)
                state = _coconut_match_set_name_state  #837 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #837 (line in Coconut source)
                always = _coconut_match_set_name_always  #837 (line in Coconut source)
                supply = _coconut_match_set_name_supply  #837 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #837 (line in Coconut source)

                ends = (_coconut.isinstance)(api, Endpoint)  #838 (line in Coconut source)
                after = lambda args: _after(parts, _checked(parts, kind, args), state, kind, supply)  #839 (line in Coconut source)
                rest = lambda args: finish(api, after(args)) if ends else eachRoute(  #840 (line in Coconut source)
                    api, after(args), kind, always, supply, finish)  #841 (line in Coconut source)
                if countArgs(parts, kind) or (ends and always):  #845 (line in Coconut source)
                    return (lambda *args: rest(args))  #844 (line in Coconut source)
                return _coconut_tail_call_of(rest)(())  #846 (line in Coconut source)

        if not _coconut_match_check_4:  #848 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #848 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("end" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ("always" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #848 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], Endpoint):  #848 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_args[0]  #848 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #848 (line in Coconut source)
                    _coconut_match_set_name_always = _coconut_match_args[3]  #848 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #848 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_40  #848 (line in Coconut source)
                    if not _coconut_match_kwargs:  #848 (line in Coconut source)
                        _coconut_match_check_4 = True  #848 (line in Coconut source)
            if _coconut_match_check_4:  #848 (line in Coconut source)
                end = _coconut_match_set_name_end  #848 (line in Coconut source)
                state = _coconut_match_set_name_state  #848 (line in Coconut source)
                always = _coconut_match_set_name_always  #848 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #848 (line in Coconut source)

                if always:  #849 (line in Coconut source)
                    return (lambda: finish(end, state))  #849 (line in Coconut source)
                return _coconut_tail_call_of(finish)(end, state)  #849 (line in Coconut source)

        if not _coconut_match_check_4:  #851 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #851 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("end" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("finish" in _coconut_match_kwargs)):  #851 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #851 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #851 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("finish")  #851 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_match_temp_41  #851 (line in Coconut source)
                if not _coconut_match_kwargs:  #851 (line in Coconut source)
                    _coconut_match_check_4 = True  #851 (line in Coconut source)
            if _coconut_match_check_4:  #851 (line in Coconut source)
                end = _coconut_match_set_name_end  #851 (line in Coconut source)
                state = _coconut_match_set_name_state  #851 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #851 (line in Coconut source)

                return _coconut_tail_call_of(finish)(end, state)  #851 (line in Coconut source)



        if _coconut_match_check_4 is False:  #809 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eachRoute', _coconut_match_args, _coconut_match_kwargs)  #809 (line in Coconut source)




if TYPE_CHECKING:  #854 (line in Coconut source)
    @_coconut_tco  #854 (line in Coconut source)
    def hoistRoutes(api: Api[T.Any, T.Any], kind: str, nat: _coconut.typing.Callable[[T.Any], T.Any], handlers: T.Any) -> T.Any:  #854 (line in Coconut source)
        """
    An API's server or client (whose arguments are of a kind that's "serverArgs"
    or "clientArgs"), with nat done to whatever each of its functions gives.
    """  #854 (line in Coconut source)

        if _coconut.isinstance(api, Several):  #865 (line in Coconut source)
            apis = api.apis  #865 (line in Coconut source)
            return tuple((hoistRoutes(api, kind, nat, one) for api, one in zip(apis, handlers)))  #866 (line in Coconut source)
        if _coconut.isinstance(api, NamedRoutes):  #867 (line in Coconut source)
            _coconut_case_api_4 = api  #867 (line in Coconut source)
            return _types.SimpleNamespace(**{  #867 (line in Coconut source)
                name: hoistRoutes(inner, kind, nat, getattr(handlers, name))  #868 (line in Coconut source)
                for name, inner in _coconut_case_api_4.named().items()})  #869 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #871 (line in Coconut source)
        if _coconut.isinstance(api, Under) and _coconut.is_instance(api.api, _coconut_case_instance_3) and _coconut.bool():  #872 (line in Coconut source)
            _coconut_case_handler_0 = handlers  #876 (line in Coconut source)
            return lambda *args: nat(_coconut_case_handler_0(*args))  #876 (line in Coconut source)
        if _coconut.isinstance(api, Under):  #877 (line in Coconut source)
            _coconut_case_api_5 = _coconut_sentinel  #877 (line in Coconut source)
            parts = api.path  #877 (line in Coconut source)
            go = _coconut_partial(hoistRoutes, _coconut_case_api_5, kind, nat)  #878 (line in Coconut source)
            return (lambda *args: go(handlers(*args))) if countArgs(parts, kind) else go(handlers)  #879 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Endpoint, _coconut.typing.cast(Endpoint, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #880 (line in Coconut source)
        if _coconut.is_instance(api, _coconut_case_instance_4):  #880 (line in Coconut source)
            _coconut_case_handler_1 = handlers  #880 (line in Coconut source)
            return lambda: nat(_coconut_case_handler_1())  #880 (line in Coconut source)
        _coconut_case_item_0 = api  #881 (line in Coconut source)
        if kind == "clientArgs" and _coconut.bool():  #881 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Raw)  #881 (line in Coconut source)
            _coconut_case_handler_2 = handlers  #881 (line in Coconut source)
            return lambda method: nat(_coconut_case_handler_2(method))  #881 (line in Coconut source)
        _coconut_case_handler_3 = handlers  #882 (line in Coconut source)
        return _coconut_case_handler_3  #882 (line in Coconut source)


else:  #854 (line in Coconut source)
    @_coconut_tco  #854 (line in Coconut source)
    @_coconut_match_params('0 api, kind, nat, handlers', {"api": 'Api[T.Any, T.Any]', "kind": 'str', "nat": '_coconut.typing.Callable[[T.Any], T.Any]', "handlers": 'T.Any', "return": 'T.Any'})  #854 (line in Coconut source)
    def hoistRoutes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #854 (line in Coconut source)
        """
    An API's server or client (whose arguments are of a kind that's "serverArgs"
    or "clientArgs"), with nat done to whatever each of its functions gives.
    """  #854 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #854 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #854 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #854 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #854 (line in Coconut source)
        if not _coconut_match_check_5:  #865 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #865 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #865 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #865 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #865 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #865 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #865 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Several):  #865 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_42, Several, 'Several', 1)  #865 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_43  #865 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_44  #865 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_45  #865 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #865 (line in Coconut source)
                        _coconut_match_set_name_apis = _coconut_match_temp_46[0]  #865 (line in Coconut source)
                        if not _coconut_match_kwargs:  #865 (line in Coconut source)
                            _coconut_match_check_5 = True  #865 (line in Coconut source)
            if _coconut_match_check_5:  #865 (line in Coconut source)
                apis = _coconut_match_set_name_apis  #865 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #865 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #865 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #865 (line in Coconut source)

                return tuple((hoistRoutes(api, kind, nat, one) for api, one in zip(apis, handlers)))  #866 (line in Coconut source)

        if not _coconut_match_check_5:  #867 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #867 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("api" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #867 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("api")  #867 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #867 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #867 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #867 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_47, NamedRoutes):  #867 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_47  #867 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_48  #867 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_49  #867 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_50  #867 (line in Coconut source)
                    if not _coconut_match_kwargs:  #867 (line in Coconut source)
                        _coconut_match_check_5 = True  #867 (line in Coconut source)
            if _coconut_match_check_5:  #867 (line in Coconut source)
                api = _coconut_match_set_name_api  #867 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #867 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #867 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #867 (line in Coconut source)

                return _coconut_tail_call_of(_types.SimpleNamespace)(**{  #867 (line in Coconut source)
                    name: hoistRoutes(inner, kind, nat, getattr(handlers, name))  #868 (line in Coconut source)
                    for name, inner in api.named().items()})  #869 (line in Coconut source)

        if not _coconut_match_check_5:  #871 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #871 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #871 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #871 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #871 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #871 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Under):  #871 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_match_temp_51, Under, 'Under', 2)  #871 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_52  #871 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_53  #871 (line in Coconut source)
                    if (_coconut_match_temp_54 is not None) and ((_coconut.isinstance)(_coconut_match_temp_54[1], Endpoint)):  #871 (line in Coconut source)
                        if not _coconut_match_kwargs:  #871 (line in Coconut source)
                            _coconut_match_check_5 = True  #871 (line in Coconut source)
            if _coconut_match_check_5:  #871 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #871 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #871 (line in Coconut source)

                return lambda *args: nat(handler(*args))  #876 (line in Coconut source)

        if not _coconut_match_check_5:  #877 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #877 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handlers" in _coconut_match_kwargs)):  #877 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #877 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #877 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #877 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handlers")  #877 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Under):  #877 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_55, Under, 'Under', 2)  #877 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_56  #877 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_57  #877 (line in Coconut source)
                    _coconut_match_set_name_handlers = _coconut_match_temp_58  #877 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #877 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_59[0]  #877 (line in Coconut source)
                        _coconut_match_set_name_api = _coconut_match_temp_59[1]  #877 (line in Coconut source)
                        if not _coconut_match_kwargs:  #877 (line in Coconut source)
                            _coconut_match_check_5 = True  #877 (line in Coconut source)
            if _coconut_match_check_5:  #877 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #877 (line in Coconut source)
                api = _coconut_match_set_name_api  #877 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #877 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #877 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #877 (line in Coconut source)

                go = _coconut_partial(hoistRoutes, api, kind, nat)  #878 (line in Coconut source)
                if countArgs(parts, kind):  #879 (line in Coconut source)
                    return (lambda *args: go(handlers(*args)))  #879 (line in Coconut source)
                return _coconut_tail_call_of(go)(handlers)  #879 (line in Coconut source)

        if not _coconut_match_check_5:  #880 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #880 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #880 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], Endpoint):  #880 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #880 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #880 (line in Coconut source)
                    _coconut_match_set_name_nat = _coconut_match_temp_60  #880 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_61  #880 (line in Coconut source)
                    if not _coconut_match_kwargs:  #880 (line in Coconut source)
                        _coconut_match_check_5 = True  #880 (line in Coconut source)
            if _coconut_match_check_5:  #880 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #880 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #880 (line in Coconut source)

                return lambda: nat(handler())  #880 (line in Coconut source)

        if not _coconut_match_check_5:  #881 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #881 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #881 (line in Coconut source)
                if _coconut_match_args[1] == "clientArgs":  #881 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #881 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("nat")  #881 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #881 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Raw):  #881 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_62, Raw, 'Raw', 0)  #881 (line in Coconut source)
                        _coconut_match_set_name_nat = _coconut_match_temp_63  #881 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_64  #881 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #881 (line in Coconut source)
                            if not _coconut_match_kwargs:  #881 (line in Coconut source)
                                _coconut_match_check_5 = True  #881 (line in Coconut source)
            if _coconut_match_check_5:  #881 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #881 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #881 (line in Coconut source)

                return lambda method: nat(handler(method))  #881 (line in Coconut source)

        if not _coconut_match_check_5:  #882 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #882 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("handler" in _coconut_match_kwargs)):  #882 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("handler")  #882 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_66  #882 (line in Coconut source)
                if not _coconut_match_kwargs:  #882 (line in Coconut source)
                    _coconut_match_check_5 = True  #882 (line in Coconut source)
            if _coconut_match_check_5:  #882 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #882 (line in Coconut source)

                return handler  #882 (line in Coconut source)



        if _coconut_match_check_5 is False:  #854 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hoistRoutes', _coconut_match_args, _coconut_match_kwargs)  #854 (line in Coconut source)




def _checked(  #885 (line in Coconut source)
    parts: T.Tuple[T.Any, ...],  #886 (line in Coconut source)
    kind: str,  #887 (line in Coconut source)
    args: T.Tuple[T.Any, ...]  #888 (line in Coconut source)
    ) -> T.Tuple[T.Any, ...]:  #889 (line in Coconut source)
    wants = [part for part in parts if countArgs((part,), kind)]  #890 (line in Coconut source)
    if len(args) != len(wants):  #891 (line in Coconut source)
        raise TypeError(  #892 (line in Coconut source)
            f"this route takes {len(wants)} arguments ({', '.join(_coconut.map(repr, wants))}), but {len(args)} were given")  #893 (line in Coconut source)
    return args  #895 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #885 (line in Coconut source)


if TYPE_CHECKING:  #898 (line in Coconut source)
    @_coconut_tco  #898 (line in Coconut source)
    def _after(parts: T.Any, args: T.Any, state: T.Any, kind: str, supply: T.Any) -> T.Any:  #898 (line in Coconut source)
        """The state that supply makes from these parts and their arguments."""  #898 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #901 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #901 (line in Coconut source)
            return state  #901 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #902 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) >= 1:  #902 (line in Coconut source)
            part = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #902 (line in Coconut source)
            rest = _coconut.tuple(parts)[1:]  #902 (line in Coconut source)
            n = countArgs((part,), kind)  #903 (line in Coconut source)
            return _after(rest, args[n:], supply(part, args[:n], state), kind, supply)  #904 (line in Coconut source)


        raise _coconut.NotImplementedError  #898 (line in Coconut source)
else:  #898 (line in Coconut source)
    @_coconut_tco  #898 (line in Coconut source)
    @_coconut_match_params('1 parts, args, state, kind, supply', {"parts": 'T.Any', "args": 'T.Any', "state": 'T.Any', "kind": 'str', "supply": 'T.Any', "return": 'T.Any'})  #898 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #898 (line in Coconut source)
        """The state that supply makes from these parts and their arguments."""  #898 (line in Coconut source)
        while True:  #898 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #898 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #898 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #898 (line in Coconut source)
            if not _coconut_match_check_6:  #901 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("state" not in _coconut_match_kwargs):  #901 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #901 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[2]  #901 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_67, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_67) == 0):  #901 (line in Coconut source)
                        if not _coconut_match_kwargs:  #901 (line in Coconut source)
                            _coconut_match_check_6 = True  #901 (line in Coconut source)
                if _coconut_match_check_6:  #901 (line in Coconut source)
                    state = _coconut_match_set_name_state  #901 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #901 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), _, state, _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #901 (line in Coconut source)

                    return state  #901 (line in Coconut source)

            if not _coconut_match_check_6:  #902 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("supply" in _coconut_match_kwargs)):  #902 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #902 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #902 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #902 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("kind")  #902 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("supply")  #902 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_68, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_68) >= 1):  #902 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_68[0]  #902 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_69  #902 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_temp_70  #902 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_71  #902 (line in Coconut source)
                        _coconut_match_set_name_supply = _coconut_match_temp_72  #902 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut.tuple(_coconut_match_temp_68)[1:]  #902 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_73  #902 (line in Coconut source)
                        if not _coconut_match_kwargs:  #902 (line in Coconut source)
                            _coconut_match_check_6 = True  #902 (line in Coconut source)
                if _coconut_match_check_6:  #902 (line in Coconut source)
                    part = _coconut_match_set_name_part  #902 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #902 (line in Coconut source)
                    args = _coconut_match_set_name_args  #902 (line in Coconut source)
                    state = _coconut_match_set_name_state  #902 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #902 (line in Coconut source)
                    supply = _coconut_match_set_name_supply  #902 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #902 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((part,) + rest, args, state, kind, supply)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #902 (line in Coconut source)

                    n = countArgs((part,), kind)  #903 (line in Coconut source)
                    try:  #904 (line in Coconut source)
                        _coconut_tre_check_0 = _after is _coconut_recursive_func_0  #904 (line in Coconut source)
                    except _coconut.NameError:  #904 (line in Coconut source)
                        _coconut_tre_check_0 = False  #904 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #904 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (rest, args[n:], supply(part, args[:n], state), kind, supply,), {}  #904 (line in Coconut source)
                        continue  #904 (line in Coconut source)
                    else:  #904 (line in Coconut source)
                        return _coconut_tail_call_of(_after)(rest, args[n:], supply(part, args[:n], state), kind, supply)  #904 (line in Coconut source)




            if _coconut_match_check_6 is False:  #898 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _after', _coconut_match_args, _coconut_match_kwargs)  #898 (line in Coconut source)
            return None  #898 (line in Coconut source)

    _coconut_recursive_func_0 = _after  #898 (line in Coconut source)



__all__ = [  #907 (line in Coconut source)
    "Api",  #908 (line in Coconut source)
    "Endpoint",  #909 (line in Coconut source)
    "Several",  #910 (line in Coconut source)
    "Under",  #911 (line in Coconut source)
    "Combinator",  #912 (line in Coconut source)
    "Steps",  #913 (line in Coconut source)
    "CaptureOf",  #914 (line in Coconut source)
    "Capture",  #915 (line in Coconut source)
    "Capture_",  #916 (line in Coconut source)
    "CaptureAll",  #917 (line in Coconut source)
    "QueryParamOf",  #918 (line in Coconut source)
    "QueryParam",  #919 (line in Coconut source)
    "QueryParam_",  #920 (line in Coconut source)
    "QueryParams",  #921 (line in Coconut source)
    "QueryFlag",  #922 (line in Coconut source)
    "QueryString",  #923 (line in Coconut source)
    "HeaderOf",  #924 (line in Coconut source)
    "Header",  #925 (line in Coconut source)
    "Header_",  #926 (line in Coconut source)
    "Host",  #927 (line in Coconut source)
    "ReqBodyOf",  #928 (line in Coconut source)
    "ReqBody",  #929 (line in Coconut source)
    "ReqBody_",  #930 (line in Coconut source)
    "RemoteHost",  #931 (line in Coconut source)
    "IsSecure",  #932 (line in Coconut source)
    "HttpVersion",  #933 (line in Coconut source)
    "Vault",  #934 (line in Coconut source)
    "WithResource",  #935 (line in Coconut source)
    "Summary",  #936 (line in Coconut source)
    "Description",  #937 (line in Coconut source)
    "OperationId",  #938 (line in Coconut source)
    "Fragment",  #939 (line in Coconut source)
    "WithNamedContext",  #940 (line in Coconut source)
    "BasicAuthData",  #941 (line in Coconut source)
    "BasicAuth",  #942 (line in Coconut source)
    "AuthenticatedRequest",  #943 (line in Coconut source)
    "AuthProtect",  #944 (line in Coconut source)
    "Verb",  #945 (line in Coconut source)
    "VerbOf",  #946 (line in Coconut source)
    "Get",  #947 (line in Coconut source)
    "Post",  #948 (line in Coconut source)
    "Put",  #949 (line in Coconut source)
    "Delete",  #950 (line in Coconut source)
    "Patch",  #951 (line in Coconut source)
    "PostCreated",  #952 (line in Coconut source)
    "PutCreated",  #953 (line in Coconut source)
    "GetAccepted",  #954 (line in Coconut source)
    "PostAccepted",  #955 (line in Coconut source)
    "DeleteAccepted",  #956 (line in Coconut source)
    "PatchAccepted",  #957 (line in Coconut source)
    "PutAccepted",  #958 (line in Coconut source)
    "GetNonAuthoritative",  #959 (line in Coconut source)
    "PostNonAuthoritative",  #960 (line in Coconut source)
    "DeleteNonAuthoritative",  #961 (line in Coconut source)
    "PatchNonAuthoritative",  #962 (line in Coconut source)
    "PutNonAuthoritative",  #963 (line in Coconut source)
    "GetResetContent",  #964 (line in Coconut source)
    "PostResetContent",  #965 (line in Coconut source)
    "GetPartialContent",  #966 (line in Coconut source)
    "NoContentVerb",  #967 (line in Coconut source)
    "GetNoContent",  #968 (line in Coconut source)
    "PostNoContent",  #969 (line in Coconut source)
    "DeleteNoContent",  #970 (line in Coconut source)
    "PatchNoContent",  #971 (line in Coconut source)
    "PutNoContent",  #972 (line in Coconut source)
    "WithStatus",  #973 (line in Coconut source)
    "UVerb",  #974 (line in Coconut source)
    "Raw",  #975 (line in Coconut source)
    "EmptyAPI",  #976 (line in Coconut source)
    "NamedRoutes",  #977 (line in Coconut source)
    "StreamOf",  #978 (line in Coconut source)
    "Stream",  #979 (line in Coconut source)
    "StreamGet",  #980 (line in Coconut source)
    "StreamPost",  #981 (line in Coconut source)
    "StreamBody",  #982 (line in Coconut source)
    "Route",  #983 (line in Coconut source)
    "countArgs",  #984 (line in Coconut source)
    "routesOf",  #985 (line in Coconut source)
    "eachRoute",  #986 (line in Coconut source)
    "hoistRoutes"]  #987 (line in Coconut source)
