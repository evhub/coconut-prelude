#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa9a30791

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Polysemy/Input.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy.Input (from the polysemy package): an effect for getting values, one
at a time.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Polysemy.Internal import Action  #9 (line in Coconut source)
from prelude.Polysemy.Internal import Effect  #9 (line in Coconut source)
from prelude.Polysemy.Internal import Sem  #9 (line in Coconut source)
from prelude.Polysemy.Internal import interpret  #9 (line in Coconut source)
from prelude.Polysemy.Internal import send  #9 (line in Coconut source)
from prelude.Polysemy.Internal import stateful  #9 (line in Coconut source)


class Input(_coconut.collections.namedtuple("Input", ()), Effect[T.Any]):  #12 (line in Coconut source)
    """
    data Input i m a where
        Input :: Input i m i
    """  #16 (line in Coconut source)


    #: input :: Member (Input i) r => Sem r i
    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ()  #12 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #12 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #12 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #12 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #12 (line in Coconut source)
        __iter_getitem__ = None  #12 (line in Coconut source)

input: Sem[T.Any] = send(Input())  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)

@_coconut_tco  #26 (line in Coconut source)
def inputs(func: _coconut.typing.Callable[[T.Any], _coconut_typevar_A_0]) -> Sem[_coconut_typevar_A_0]:  #23 (line in Coconut source)
    """
    inputs :: forall i j r. Member (Input i) r => (i -> j) -> Sem r j
    """  #26 (line in Coconut source)
    return _coconut_tail_call_of(input.__fmap__)(func)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputs)  #23 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #30 (line in Coconut source)

@_coconut_tco  #33 (line in Coconut source)
def runInputConst(value: T.Any, m: Action[_coconut_typevar_A_1]) -> Sem[_coconut_typevar_A_1]:  #30 (line in Coconut source)
    """
    runInputConst :: i -> Sem (Input i ': r) a -> Sem r a
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(Input, lambda _: Sem.__pure__(value), m)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInputConst)  #30 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #37 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def runInputList(values: _coconut.typing.Iterable[T.Any], m: Action[_coconut_typevar_A_2]) -> Sem[_coconut_typevar_A_2]:  #37 (line in Coconut source)
    """
    runInputList :: [i] -> Sem (Input (Maybe i) ': r) a -> Sem r a
    -- gives each of some values, and then Nothing
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(stateful(Input, lambda _, xs: Sem.__pure__(_uncons(xs)), values, m).__fmap__)(_coconut.operator.itemgetter((1)))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInputList)  #37 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    def _uncons(xs: _coconut.typing.Iterable[T.Any]) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[T.Any], Maybe[T.Any]]):  #45 (line in Coconut source)

        _coconut_case_item_0 = xs  #47 (line in Coconut source)
        if _coconut.bool():  #47 (line in Coconut source)
            x = _coconut_case_xs_0 = _coconut_sentinel  #47 (line in Coconut source)
            return (_coconut_case_xs_0, Just(x))  #47 (line in Coconut source)
        return (xs, nothing)  #48 (line in Coconut source)


else:  #45 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": '_coconut.typing.Iterable[T.Any]', "return": '(_coconut.typing.Tuple[_coconut.typing.Iterable[T.Any], Maybe[T.Any]])'})  #45 (line in Coconut source)
    def _uncons(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_taken_0 = None  # type: _coconut.typing.Any  #45 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #47 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.iter(_coconut_match_args[0])  #47 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_taken_0 = _coconut_match_take(_coconut_match_temp_0, _coconut_match_args[0], 1, _coconut_match_taken_0)  #47 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_1) >= 1:  #47 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #47 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_0  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                x = _coconut_match_set_name_x  #47 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #47 (line in Coconut source)
                if not TYPE_CHECKING:  #47 (line in Coconut source)
                    xs = _coconut_match_rest(xs, _coconut_match_args[0], 1, _coconut_match_taken_0)  #47 (line in Coconut source)

                return (xs, Just(x))  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #48 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_2  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #48 (line in Coconut source)
                if not TYPE_CHECKING:  #48 (line in Coconut source)
                    xs = _coconut_match_rest(xs, xs, 0, _coconut_match_taken_0)  #48 (line in Coconut source)

                return (xs, nothing)  #48 (line in Coconut source)



        if _coconut_match_check_0 is False:  #45 (line in Coconut source)
            if _coconut_match_taken_0 is not None and _coconut_FunctionMatchError is not _coconut_MatchError and not TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_pattern_iterators(_coconut_FunctionMatchError, _coconut_match_args[0], _coconut_match_taken_0)  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _uncons', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def runInputSem(action: Action[T.Any], m: Action[_coconut_typevar_A_3]) -> Sem[_coconut_typevar_A_3]:  #51 (line in Coconut source)
    """
    runInputSem :: forall i r a. Sem r i -> Sem (Input i ': r) a -> Sem r a
    -- does an action for each input
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(Input, lambda _: action, m)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInputSem)  #51 (line in Coconut source)


__all__ = [  #59 (line in Coconut source)
    "Input",  #60 (line in Coconut source)
    "inputs",  #61 (line in Coconut source)
    "runInputConst",  #62 (line in Coconut source)
    "runInputList",  #63 (line in Coconut source)
    "runInputSem"]  #64 (line in Coconut source)
