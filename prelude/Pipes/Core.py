#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7d39c08b

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Pipes/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Core: the bidirectional operations that the rest of Pipes is made of.
Each request or respond both sends a value and gets one back, and there are
five ways to compose the functions that do so, each of which is a category:

    respond with (/>/), request with composeRequest (Haskell's (\\>\\)),
    push with (>~>), pull with (>+>), and pure with (>=>)

Coconut's operators can't contain backslashes, so those are functions here.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.Pipes import Proxy  #15 (line in Coconut source)
from prelude.Pipes import Effect  #15 (line in Coconut source)
from prelude.Pipes import asProxy  #15 (line in Coconut source)
from prelude.Pipes import runEffect  #15 (line in Coconut source)
from prelude.Pipes import Stepped  #15 (line in Coconut source)
from prelude.Pipes import Finished  #15 (line in Coconut source)
from prelude.Pipes import Awaited  #15 (line in Coconut source)
from prelude.Pipes import Yielded  #15 (line in Coconut source)
from prelude.Pipes import step  #15 (line in Coconut source)
from prelude.Pipes import request  #15 (line in Coconut source)
from prelude.Pipes import respond  #15 (line in Coconut source)
from prelude.Pipes import for_  #15 (line in Coconut source)
from prelude.Pipes import _Feed  #15 (line in Coconut source)
from prelude.Pipes import _Under  #15 (line in Coconut source)
from prelude.Pipes import _Return  #15 (line in Coconut source)
from prelude.Pipes import _coconut_op_U2b_U3e_U3e  #15 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U3e_U7e  #15 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    _Kleisli = _coconut.TypeAliasType("_Kleisli", '_coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _Kleisli = _coconut_type_alias('_Kleisli', '_coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]]', _coconut.globals())  #36 (line in Coconut source)



# The respond category:


def composeRespond(func: _Kleisli, body: _Kleisli) -> _Kleisli:  #42 (line in Coconut source)
    """
    (/>/) :: Functor m => (a -> Proxy x' x b' b m a') -> (b -> Proxy x' x c' c m b') -> a -> Proxy x' x c' c m a'
    """  #45 (line in Coconut source)
    return lambda x: for_(func(x), body)  #46 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeRespond)  #42 (line in Coconut source)


_coconut_op_U2f_U3e_U2f = composeRespond  #53 (line in Coconut source)

#: (//>) :: Functor m => Proxy x' x b' b m a' -> (b -> Proxy x' x c' c m b') -> Proxy x' x c' c m a'
#: -- replaces each respond (that's for_)
_coconut_op_U2f_U2f_U3e = for_  #57 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def forFrom(  #60 (line in Coconut source)
    body: _Kleisli,  #61 (line in Coconut source)
    p: Proxy[T.Any, T.Any, T.Any]  #62 (line in Coconut source)
    ) -> Proxy[T.Any, T.Any, T.Any]:  #63 (line in Coconut source)
    """
    (<//) :: Functor m => (b -> Proxy x' x c' c m b') -> Proxy x' x b' b m a' -> Proxy x' x c' c m a'
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(for_)(p, body)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forFrom)  #60 (line in Coconut source)


_coconut_op_U3c_U2f_U2f = forFrom  #70 (line in Coconut source)


# The request category:


@_coconut_tco  #76 (line in Coconut source)
def feedRequests(  #76 (line in Coconut source)
    source: _Kleisli,  #77 (line in Coconut source)
    p: Proxy[T.Any, T.Any, T.Any]  #78 (line in Coconut source)
    ) -> Proxy[T.Any, T.Any, T.Any]:  #79 (line in Coconut source)
    """
    (>\\\\) :: Functor m => (b' -> Proxy a' a y' y m b) -> Proxy b' b y' y m c -> Proxy a' a y' y m c
    -- replaces each request(x) in p with source(x)
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(p, _Feed(source))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feedRequests)  #76 (line in Coconut source)


def composeRequest(source: _Kleisli, func: _Kleisli) -> _Kleisli:  #87 (line in Coconut source)
    """
    (\\>\\) :: Functor m => (b' -> Proxy a' a y' y m b) -> (c' -> Proxy b' b y' y m c) -> c' -> Proxy a' a y' y m c
    """  #90 (line in Coconut source)
    return lambda x: feedRequests(source, func(x))  #91 (line in Coconut source)


# The push category:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeRequest)  #87 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def push(x: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #97 (line in Coconut source)
    """
    push :: Functor m => a -> Proxy a' a a' a m r
    -- the identity of (>~>): sends values down and requests up, starting
    --  with x
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(respond(x), request), push)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(push)  #97 (line in Coconut source)


def composePush(func: _Kleisli, receive: _Kleisli) -> _Kleisli:  #106 (line in Coconut source)
    """
    (>~>) :: Functor m => (_a -> Proxy a' a b' b m r) -> (b -> Proxy b' b c' c m r) -> _a -> Proxy a' a c' c m r
    """  #109 (line in Coconut source)
    return lambda x: (_coconut_op_U3e_U3e_U7e)(func(x), receive)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composePush)  #106 (line in Coconut source)


_coconut_op_U3e_U7e_U3e = composePush  #114 (line in Coconut source)


# The pull category:


@_coconut_tco  #120 (line in Coconut source)
def pull(x: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #120 (line in Coconut source)
    """
    pull :: Functor m => a' -> Proxy a' a a' a m r
    -- the identity of (>+>): sends requests up and values down, starting
    --  with x
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(request(x), respond), pull)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pull)  #120 (line in Coconut source)


def composePull(serve: _Kleisli, func: _Kleisli) -> _Kleisli:  #129 (line in Coconut source)
    """
    (>+>) :: Functor m => (b' -> Proxy a' a b' b m r) -> (_c' -> Proxy b' b c' c m r) -> _c' -> Proxy a' a c' c m r
    """  #132 (line in Coconut source)
    return lambda x: (_coconut_op_U2b_U3e_U3e)(serve, func(x))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composePull)  #129 (line in Coconut source)


_coconut_op_U3e_U2b_U3e = composePull  #137 (line in Coconut source)


# Turning proxies around:


@_coconut_tco  #143 (line in Coconut source)
def reflect(p: Proxy[T.Any, T.Any, T.Any]) -> Proxy[T.Any, T.Any, T.Any]:  #143 (line in Coconut source)
    """
    reflect :: Functor m => Proxy a' a b' b m r -> Proxy b b' a a' m r
    -- upside down: each request becomes a respond, and the other way around
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of((bind))(step(p), _reflect)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflect)  #143 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def _reflect(stepped: Stepped[T.Any, T.Any, T.Any]) -> Proxy[T.Any, T.Any, T.Any]:  #151 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #151 (line in Coconut source)
            if _coconut.isinstance(stepped, _coconut.unhandled_data_type(Finished, 1)[0] or Finished) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Awaited, 2)[0] or Awaited) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Yielded, 2)[0] or Yielded):  #151 (line in Coconut source)
                pass  #151 (line in Coconut source)
            else:  #151 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #151 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Finished, 'Finished', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Awaited, 'Awaited', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Yielded, 'Yielded', 2)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished):  #153 (line in Coconut source)
            result = _coconut.data_fields_tuple(_coconut.fields_of(Finished)(stepped))[0]  #153 (line in Coconut source)
            return _Return(result)  #153 (line in Coconut source)
        if _coconut.isinstance(stepped, Awaited):  #154 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Awaited)(stepped))[0]  #154 (line in Coconut source)
            _coconut_case_resume_0 = _coconut.data_fields_tuple(_coconut.fields_of(Awaited)(stepped))[1]  #154 (line in Coconut source)
            return (bind)(respond(_coconut_case_x_0), (lambda y: reflect(_coconut_case_resume_0(y))))  #154 (line in Coconut source)
        if _coconut.isinstance(stepped, Yielded):  #155 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Yielded)(stepped))[0]  #155 (line in Coconut source)
            _coconut_case_resume_1 = _coconut.data_fields_tuple(_coconut.fields_of(Yielded)(stepped))[1]  #155 (line in Coconut source)
            return (bind)(request(_coconut_case_x_1), (lambda y: reflect(_coconut_case_resume_1(y))))  #155 (line in Coconut source)


        raise _coconut.NotImplementedError  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('1 stepped', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": 'Proxy[T.Any, T.Any, T.Any]'})  #151 (line in Coconut source)
    def _reflect(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        if not _coconut_match_check_0:  #153 (line in Coconut source)
            if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Finished if TYPE_CHECKING or _coconut_type(Finished) is _coconut_type else _coconut_checkable(Finished)):  #153 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Finished, 'Finished', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_1[0]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_0 = True  #153 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #153 (line in Coconut source)
                        _coconut_match_check_0 = None  #153 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Finished, 'Finished', 1, ())  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)
                result = _coconut_match_set_name_result  #153 (line in Coconut source)

                return _coconut_tail_call_of(_Return)(result)  #153 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Awaited if TYPE_CHECKING or _coconut_type(Awaited) is _coconut_type else _coconut_checkable(Awaited)):  #154 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Awaited, 'Awaited', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #154 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_3[1]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_0 = True  #154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #154 (line in Coconut source)
                        _coconut_match_check_0 = None  #154 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Awaited, 'Awaited', 2, ())  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #154 (line in Coconut source)

                return _coconut_tail_call_of((bind))(respond(x), (lambda y: reflect(resume(y))))  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Yielded if TYPE_CHECKING or _coconut_type(Yielded) is _coconut_type else _coconut_checkable(Yielded)):  #155 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Yielded, 'Yielded', 2)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #155 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #155 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_5[1]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_0 = True  #155 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #155 (line in Coconut source)
                        _coconut_match_check_0 = None  #155 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Yielded, 'Yielded', 2, ())  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                x = _coconut_match_set_name_x  #155 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #155 (line in Coconut source)

                return _coconut_tail_call_of((bind))(request(x), (lambda y: reflect(resume(y))))  #155 (line in Coconut source)



        if not _coconut_match_check_0:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reflect', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #151 (line in Coconut source)




__all__ = [  #158 (line in Coconut source)
    "Proxy",  #159 (line in Coconut source)
    "Effect",  #160 (line in Coconut source)
    "asProxy",  #161 (line in Coconut source)
    "runEffect",  #162 (line in Coconut source)
    "request",  #163 (line in Coconut source)
    "respond",  #164 (line in Coconut source)
    "composeRespond",  #165 (line in Coconut source)
    "forFrom",  #166 (line in Coconut source)
    "for_",  #167 (line in Coconut source)
    "feedRequests",  #168 (line in Coconut source)
    "composeRequest",  #169 (line in Coconut source)
    "push",  #170 (line in Coconut source)
    "composePush",  #171 (line in Coconut source)
    "pull",  #172 (line in Coconut source)
    "composePull",  #173 (line in Coconut source)
    "reflect", "_coconut_op_U2f_U3e_U2f", "_coconut_op_U2f_U2f_U3e", "_coconut_op_U3c_U2f_U2f", "_coconut_op_U3e_U7e_U3e", "_coconut_op_U3e_U2b_U3e", "_coconut_op_U2b_U3e_U3e", "_coconut_op_U3e_U3e_U7e"]  #174 (line in Coconut source)
