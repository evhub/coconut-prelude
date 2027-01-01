#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x630516ff

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/Polysemy/Reader.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy.Reader (from the polysemy package): an effect for a value from
around a program, such as its settings.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Polysemy.Input import Input  #8 (line in Coconut source)
from prelude.Polysemy.Internal import Action  #9 (line in Coconut source)
from prelude.Polysemy.Internal import Effect  #9 (line in Coconut source)
from prelude.Polysemy.Internal import Sem  #9 (line in Coconut source)
from prelude.Polysemy.Internal import interpret  #9 (line in Coconut source)
from prelude.Polysemy.Internal import interpretH  #9 (line in Coconut source)
from prelude.Polysemy.Internal import pureT  #9 (line in Coconut source)
from prelude.Polysemy.Internal import runT  #9 (line in Coconut source)
from prelude.Polysemy.Internal import send  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)
class Reader(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    """
    data Reader i m a where
        Ask   :: Reader i m i
        Local :: (i -> i) -> m a -> Reader i m a
    """  #26 (line in Coconut source)


class Ask(_coconut.collections.namedtuple("Ask", ()), Reader[T.Any]):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #29 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #29 (line in Coconut source)
        __iter_getitem__ = None  #29 (line in Coconut source)

class Local(_coconut.NamedTuple("Local", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("action", 'Action[T.Any]')]), Reader[T.Any]):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('func', 'action')  #30 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #30 (line in Coconut source)
        action: Action[T.Any]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, action,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #30 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #30 (line in Coconut source)
        __iter_getitem__ = None  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'action'))  #30 (line in Coconut source)


#: ask :: Member (Reader i) r => Sem r i
ask: Sem[T.Any] = send(Ask())  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)

@_coconut_tco  #40 (line in Coconut source)
def asks(func: _coconut.typing.Callable[[T.Any], _coconut_typevar_A_1]) -> Sem[_coconut_typevar_A_1]:  #37 (line in Coconut source)
    """
    asks :: forall i j r. Member (Reader i) r => (i -> j) -> Sem r j
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(ask.__fmap__)(func)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asks)  #37 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def local(func: _coconut.typing.Callable[[T.Any], T.Any], m: Action[_coconut_typevar_A_2]) -> Sem[_coconut_typevar_A_2]:  #44 (line in Coconut source)
    """
    local :: Member (Reader i) r => (i -> i) -> Sem r a -> Sem r a
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(send)(Local(func, m))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(local)  #44 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def runReader(value: T.Any, m: Action[_coconut_typevar_A_3]) -> Sem[_coconut_typevar_A_3]:  #51 (line in Coconut source)
    """
    runReader :: i -> Sem (Reader i ': r) a -> Sem r a
    """  #54 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        @_coconut_tco  #56 (line in Coconut source)
        def _coconut_where_handler_0(op: _coconut.typing.Union[Ask, Local]) -> Sem[T.Any]:  #56 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #56 (line in Coconut source)
                if _coconut.isinstance(op, Ask) or _coconut.isinstance(op, Local):  #56 (line in Coconut source)
                    pass  #56 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut.match_must_be_total(op)  #56 (line in Coconut source)
            if _coconut.isinstance(op, Ask):  #58 (line in Coconut source)
                return pureT(value)  #58 (line in Coconut source)
            if _coconut.isinstance(op, Local):  #59 (line in Coconut source)
                func = op.func  #59 (line in Coconut source)
                action = op.action  #59 (line in Coconut source)
                return runT(action).__bind__(_coconut_partial(runReader, func(value)))  #59 (line in Coconut source)


            raise _coconut.NotImplementedError  #56 (line in Coconut source)
    else:  #56 (line in Coconut source)
        @_coconut_tco  #56 (line in Coconut source)
        @_coconut_match_params('1 op', {"op": '_coconut.typing.Union[Ask, Local]', "return": 'Sem[T.Any]'}, closure={"_coconut": lambda: _coconut, "Ask": lambda: Ask, "Local": lambda: Local, "Sem": lambda: Sem, "T": lambda: T})  #56 (line in Coconut source)
        def _coconut_where_handler_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #56 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
            if not _coconut_match_check_0:  #58 (line in Coconut source)
                if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #58 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Ask):  #58 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Ask, 'Ask', 0)  #58 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #58 (line in Coconut source)
                            if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                _coconut_match_check_0 = True  #58 (line in Coconut source)
                if _coconut_match_check_0:  #58 (line in Coconut source)

                    return _coconut_tail_call_of(pureT)(value)  #58 (line in Coconut source)

            if not _coconut_match_check_0:  #59 (line in Coconut source)
                if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #59 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Local):  #59 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Local, 'Local', 2)  #59 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #59 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_3[0]  #59 (line in Coconut source)
                            _coconut_match_set_name_action = _coconut_match_temp_3[1]  #59 (line in Coconut source)
                            if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                _coconut_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)
                    func = _coconut_match_set_name_func  #59 (line in Coconut source)
                    action = _coconut_match_set_name_action  #59 (line in Coconut source)

                    return _coconut_tail_call_of(runT(action).__bind__)(_coconut_partial(runReader, func(value)))  #59 (line in Coconut source)



            if _coconut_match_check_0 is False:  #56 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def handler', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)




    return _coconut_tail_call_of(interpretH)(Reader, _coconut_where_handler_0, m)  #55 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReader)  #51 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def inputToReader(m: Action[_coconut_typevar_A_4]) -> Sem[_coconut_typevar_A_4]:  #62 (line in Coconut source)
    """
    inputToReader :: Member (Reader i) r => Sem (Input i ': r) a -> Sem r a
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(Input, lambda _: ask, m)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputToReader)  #62 (line in Coconut source)


__all__ = [  #69 (line in Coconut source)
    "Reader",  #70 (line in Coconut source)
    "Ask",  #71 (line in Coconut source)
    "Local",  #72 (line in Coconut source)
    "ask",  #73 (line in Coconut source)
    "asks",  #74 (line in Coconut source)
    "local",  #75 (line in Coconut source)
    "runReader",  #76 (line in Coconut source)
    "inputToReader"]  #77 (line in Coconut source)
