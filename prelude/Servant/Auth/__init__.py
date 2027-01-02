#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9b94afea

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Servant/Auth/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.Auth (the servant-auth package, and servant-auth-client's Token): users
who show who they are with a JSON web token, in a header or in a cookie, or with
a name and password.

    api = Auth([JWT, Cookie], User) / ("name" / Get([JSON], str) | "email" / Get([JSON], str))

A server gets an AuthResult[User] before any other arguments, and decides what
to do if it isn't Authenticated: Servant.Auth.Server has the rest of what it
needs. A client gives a Token, from anywhere that has made one. Servant.Docs and
Servant.OpenApi know about an Auth too.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.deriving import Foldable  #16 (line in Coconut source)
from prelude.base.deriving import Functor  #16 (line in Coconut source)
from prelude.base.deriving import Ord  #16 (line in Coconut source)
from prelude.base.deriving import Read  #16 (line in Coconut source)
from prelude.base.deriving import Traversable  #16 (line in Coconut source)
from prelude.base.deriving import deriving  #16 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #17 (line in Coconut source)
from prelude.Servant.API.Internal import Combinator  #18 (line in Coconut source)
from prelude.typevars import TypeForm  #19 (line in Coconut source)


# Results:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_AuthResult: 'AuthResult[_coconut.typing.Any]'  #26 (line in Coconut source)
@deriving(Ord, Read, Functor, Foldable, Traversable)  #25 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AuthResult'))  #26 (line in Coconut source)
class _coconut_union_AuthResult(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
    """
    data AuthResult val = BadPassword | NoSuchUser | Authenticated val | Indefinite
    -- Indefinite is when there's nothing to go by, or it's no good, so that
    --  another way can be tried: as a Monoid, the first that isn't that
    """  #31 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_AuthResult[_coconut.typing.Any]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AuthResult[_coconut.typing.Any]]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('BadPassword', 'NoSuchUser', 'Authenticated', 'Indefinite')  #26 (line in Coconut source)

    @staticmethod  #38 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> AuthResult[_coconut_typevar_B_0]:  #39 (line in Coconut source)
        return Authenticated(x)  #39 (line in Coconut source)


    if TYPE_CHECKING:  #41 (line in Coconut source)
        @_coconut_tco  #41 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[BadPassword[_coconut_typevar_A_0], NoSuchUser[_coconut_typevar_A_0], Authenticated[_coconut_typevar_A_0], Indefinite[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], AuthResult[_coconut_typevar_B_1]]) -> AuthResult[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)

            if _coconut.isinstance(self, Authenticated):  #43 (line in Coconut source)
                user = self.user  #43 (line in Coconut source)
                return func(user)  #43 (line in Coconut source)
            failed = self  #44 (line in Coconut source)
            return T.cast(T.Any, failed)  #44 (line in Coconut source)

    else:  #41 (line in Coconut source)
        @_coconut_tco  #41 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #41 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #41 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #41 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #41 (line in Coconut source)
            if not _coconut_match_check_0:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #43 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Authenticated):  #43 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Authenticated, 'Authenticated', 1)  #43 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #43 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #43 (line in Coconut source)
                            _coconut_match_set_name_user = _coconut_match_temp_2[0]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    user = _coconut_match_set_name_user  #43 (line in Coconut source)
                    func = _coconut_match_set_name_func  #43 (line in Coconut source)

                    return _coconut_tail_call_of(func)(user)  #43 (line in Coconut source)

            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("failed" not in _coconut_match_kwargs):  #44 (line in Coconut source)
                    _coconut_match_set_name_failed = _coconut_match_args[0]  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    failed = _coconut_match_set_name_failed  #44 (line in Coconut source)

                    return T.cast(T.Any, failed)  #44 (line in Coconut source)


            if _coconut_match_check_0 is False:  #41 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




    if TYPE_CHECKING:  #46 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[BadPassword[_coconut_typevar_A_0], NoSuchUser[_coconut_typevar_A_0], Authenticated[_coconut_typevar_A_0], Indefinite[_coconut_typevar_A_0]], other: AuthResult[_coconut_typevar_B_2]) -> AuthResult[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)

            if _coconut.isinstance(self, Indefinite):  #48 (line in Coconut source)
                return other  #48 (line in Coconut source)
            result = self  #49 (line in Coconut source)
            return result  #49 (line in Coconut source)

    else:  #46 (line in Coconut source)
        @_coconut_match_params('1 self, other')  #46 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #46 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #46 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
            if not _coconut_match_check_1:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #48 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Indefinite):  #48 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, Indefinite, 'Indefinite', 0)  #48 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_4  #48 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_1 = True  #48 (line in Coconut source)
                if _coconut_match_check_1:  #48 (line in Coconut source)
                    other = _coconut_match_set_name_other  #48 (line in Coconut source)

                    return other  #48 (line in Coconut source)

            if not _coconut_match_check_1:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #49 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[0]  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_1 = True  #49 (line in Coconut source)
                if _coconut_match_check_1:  #49 (line in Coconut source)
                    result = _coconut_match_set_name_result  #49 (line in Coconut source)

                    return result  #49 (line in Coconut source)


            if _coconut_match_check_1 is False:  #46 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__[B]', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




    @staticmethod  #51 (line in Coconut source)
    def __mempty__() -> AuthResult[T.Any]:  #52 (line in Coconut source)
        return Indefinite()  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __alt__(self: _coconut.typing.Union[BadPassword[_coconut_typevar_A_0], NoSuchUser[_coconut_typevar_A_0], Authenticated[_coconut_typevar_A_0], Indefinite[_coconut_typevar_A_0]], other: AuthResult[_coconut_typevar_B_3]) -> AuthResult[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    def __empty__() -> AuthResult[T.Any]:  #58 (line in Coconut source)
        return Indefinite()  #58 (line in Coconut source)


    # In an API:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #26 (line in Coconut source)
class BadPassword(_coconut_union_AuthResult[_coconut_typevar_A_0], _coconut.collections.namedtuple("BadPassword", ()), _coconut.union_variant):  #32 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class NoSuchUser(_coconut_union_AuthResult[_coconut_typevar_A_0], _coconut.collections.namedtuple("NoSuchUser", ()), _coconut.union_variant):  #33 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_Authenticated(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __match_args__ = ('user',)  #34 (line in Coconut source)
        def __new__(cls, user: '_coconut_typevar_A_0'):  #34 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def user(self) -> '_coconut_typevar_A_0':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_Authenticated(_coconut.NamedTuple("Authenticated", [("user", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class Authenticated(_coconut_union_AuthResult[_coconut_typevar_A_0], _coconut_data_fields_Authenticated[_coconut_typevar_A_0], _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('user',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        user: _coconut_typevar_A_0  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (user,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('user',))  #34 (line in Coconut source)
class Indefinite(_coconut_union_AuthResult[_coconut_typevar_A_0], _coconut.collections.namedtuple("Indefinite", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    AuthResult: _coconut.typing.TypeAlias = _coconut.typing.Union[BadPassword[_coconut_typevar_A_0], NoSuchUser[_coconut_typevar_A_0], Authenticated[_coconut_typevar_A_0], Indefinite[_coconut_typevar_A_0]]  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_AuthResult.__union_variants__ = (BadPassword, NoSuchUser, Authenticated, Indefinite)  #26 (line in Coconut source)
    _coconut_union_AuthResult.__union__ = _coconut_union_AuthResult  #26 (line in Coconut source)
    AuthResult = _coconut_union_AuthResult  #26 (line in Coconut source)

class JWT():  #64 (line in Coconut source)
    """
    data JWT
    -- a JSON web token, in the header Authorization: Bearer ...
    """  #68 (line in Coconut source)


class Cookie():  #71 (line in Coconut source)
    """
    data Cookie
    -- a JSON web token in a cookie. So that no other site can use it, a request
    --  also has to have a header with the same value as another cookie, which
    --  only the pages of this one can read.
    """  #77 (line in Coconut source)


class BasicAuth():  #80 (line in Coconut source)
    """
    data BasicAuth
    -- a name and password (this isn't Servant's BasicAuth, which is a part of
    --  an API by itself)
    """  #85 (line in Coconut source)


class Bearer():  #88 (line in Coconut source)
    """
    data Bearer
    -- anything that has a token, for a client whose server isn't one of these
    """  #92 (line in Coconut source)


class Token(_coconut.NamedTuple("Token", [("getToken", 'bytes')])):  #95 (line in Coconut source)
    """
    newtype Token = Token {getToken :: ByteString}
    -- what a client has for an Auth
    """  #99 (line in Coconut source)


    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('getToken',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        getToken: bytes  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getToken,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getToken',))  #95 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #102 (line in Coconut source)
if TYPE_CHECKING:  #102 (line in Coconut source)
    class _coconut_data_fields_Auth(_coconut.typing.Tuple['_coconut.typing.Sequence[T.Any]', 'TypeForm[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #102 (line in Coconut source)
        __match_args__ = ('auths', 'userType')  #102 (line in Coconut source)
        def __new__(cls,  #102 (line in Coconut source)
            auths: '_coconut.typing.Sequence[T.Any]',  #103 (line in Coconut source)
            userType: 'TypeForm[_coconut_typevar_A_1]'):  #104 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #102 (line in Coconut source)
        @_coconut.property  #102 (line in Coconut source)
        def auths(self) -> '_coconut.typing.Sequence[T.Any]':  #102 (line in Coconut source)
            raise _coconut.NotImplementedError()  #102 (line in Coconut source)
        @_coconut.property  #102 (line in Coconut source)
        def userType(self) -> 'TypeForm[_coconut_typevar_A_1]':  #102 (line in Coconut source)
            raise _coconut.NotImplementedError()  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    class _coconut_data_fields_Auth(_coconut.NamedTuple("Auth", [("auths", '_coconut.typing.Sequence[T.Any]'), ("userType", 'TypeForm[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #102 (line in Coconut source)
        __slots__ = ()  #102 (line in Coconut source)
class Auth(_coconut_data_fields_Auth[_coconut_typevar_A_1],  #102 (line in Coconut source)
    Combinator[T.Tuple[AuthResult[_coconut_typevar_A_1]], T.Tuple[Token]], _coconut.typing.Generic[_coconut_typevar_A_1]):  #105 (line in Coconut source)
    """
    data Auth (auths :: [Type]) val
    -- the ways to find out who a user is, in the order they're tried in
    """  #109 (line in Coconut source)

    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('auths', 'userType')  #102 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #102 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #102 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        auths: _coconut.typing.Sequence[T.Any]  #102 (line in Coconut source)
        userType: TypeForm[_coconut_typevar_A_1]  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (auths, userType,) = _coconut.data_field_getters(2)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #102 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #102 (line in Coconut source)
        __iter_getitem__ = None  #102 (line in Coconut source)

    @_coconut_tco  #111 (line in Coconut source)
    def __addToRequest__(self, req: T.Any, token: Token) -> T.Any:  #111 (line in Coconut source)
        if JWT not in self.auths and Bearer not in self.auths:  #112 (line in Coconut source)
            raise TypeError(  #113 (line in Coconut source)
                f"a client can only use a token for JWT or Bearer, and there's neither in {self}")  #114 (line in Coconut source)
        return _coconut_tail_call_of(req._replace)(requestHeaders=(  #116 (line in Coconut source)
            (hAuthorization, b"Bearer " + token.getToken), *req.requestHeaders))  #117 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('auths', 'userType'))  #116 (line in Coconut source)

__all__ = [  #121 (line in Coconut source)
    "AuthResult",  #122 (line in Coconut source)
    "BadPassword",  #123 (line in Coconut source)
    "NoSuchUser",  #124 (line in Coconut source)
    "Authenticated",  #125 (line in Coconut source)
    "Indefinite",  #126 (line in Coconut source)
    "JWT",  #127 (line in Coconut source)
    "Cookie",  #128 (line in Coconut source)
    "BasicAuth",  #129 (line in Coconut source)
    "Bearer",  #130 (line in Coconut source)
    "Token",  #131 (line in Coconut source)
    "Auth"]  #132 (line in Coconut source)
