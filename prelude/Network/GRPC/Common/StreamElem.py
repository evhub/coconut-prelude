#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfda33a9c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/GRPC/Common/StreamElem.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Common.StreamElem (the grapesy package): what's next in a stream
of messages, of which the last one can be known to be that. Its functions have
names that others have too, so import them by name:

    from prelude.Network.GRPC.Common.StreamElem import mapM_ as sendEach
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_AnyStreamElem: 'AnyStreamElem[_coconut.typing.Any, _coconut.typing.Any]'  #15 (line in Coconut source)
class _coconut_union_AnyStreamElem(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_A_0]):  #15 (line in Coconut source)
    """
    data StreamElem b a = StreamElem a | FinalElem a b | NoMoreElems b
    -- FinalElem is StreamElem and then NoMoreElems, when that's known already
    """  #19 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_AnyStreamElem[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyStreamElem[_coconut.typing.Any, _coconut.typing.Any]]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('StreamElem', 'FinalElem', 'NoMoreElems')  #15 (line in Coconut source)

    if TYPE_CHECKING:  #24 (line in Coconut source)
        def __bimap__(self: _coconut.typing.Union[StreamElem[_coconut_typevar_B_0, _coconut_typevar_A_0], FinalElem[_coconut_typevar_B_0, _coconut_typevar_A_0], NoMoreElems[_coconut_typevar_B_0, _coconut_typevar_A_0]], onTrailers: _coconut.typing.Callable[[T.Any], _coconut_typevar_C_0], onElem: _coconut.typing.Callable[[T.Any], _coconut_typevar_D_0]) -> AnyStreamElem[_coconut_typevar_C_0, _coconut_typevar_D_0]:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #24 (line in Coconut source)
                if _coconut.isinstance(self, StreamElem) or _coconut.isinstance(self, FinalElem) or _coconut.isinstance(self, NoMoreElems):  #24 (line in Coconut source)
                    pass  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #24 (line in Coconut source)
            if _coconut.isinstance(self, StreamElem):  #26 (line in Coconut source)
                _coconut_case_x_0 = self.elem  #26 (line in Coconut source)
                _coconut_case_f_0 = onElem  #26 (line in Coconut source)
                return StreamElem(_coconut_case_f_0(_coconut_case_x_0))  #26 (line in Coconut source)
            if _coconut.isinstance(self, FinalElem):  #27 (line in Coconut source)
                _coconut_case_x_1 = self.elem  #27 (line in Coconut source)
                _coconut_case_y_0 = self.trailers  #27 (line in Coconut source)
                _coconut_case_g_0 = onTrailers  #27 (line in Coconut source)
                _coconut_case_f_1 = onElem  #27 (line in Coconut source)
                return FinalElem(_coconut_case_f_1(_coconut_case_x_1), _coconut_case_g_0(_coconut_case_y_0))  #27 (line in Coconut source)
            if _coconut.isinstance(self, NoMoreElems):  #28 (line in Coconut source)
                _coconut_case_y_1 = self.trailers  #28 (line in Coconut source)
                _coconut_case_g_1 = onTrailers  #28 (line in Coconut source)
                return NoMoreElems(_coconut_case_g_1(_coconut_case_y_1))  #28 (line in Coconut source)

            raise _coconut.NotImplementedError  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        @_coconut_match_params('3 self, onTrailers, onElem')  #24 (line in Coconut source)
        def __bimap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #24 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #24 (line in Coconut source)
            if not _coconut_match_check_0:  #26 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #26 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("f" in _coconut_match_kwargs)):  #26 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("f")  #26 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, StreamElem):  #26 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is StreamElem and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, StreamElem, 'StreamElem', 1)  #26 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_1  #26 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #26 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)
                    x = _coconut_match_set_name_x  #26 (line in Coconut source)
                    f = _coconut_match_set_name_f  #26 (line in Coconut source)

                    return StreamElem(f(x))  #26 (line in Coconut source)

            if not _coconut_match_check_0:  #27 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #27 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("f" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #27 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #27 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("f")  #27 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, FinalElem):  #27 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is FinalElem and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, FinalElem, 'FinalElem', 2)  #27 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_4  #27 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_5  #27 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #27 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #27 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_6[1]  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    x = _coconut_match_set_name_x  #27 (line in Coconut source)
                    y = _coconut_match_set_name_y  #27 (line in Coconut source)
                    g = _coconut_match_set_name_g  #27 (line in Coconut source)
                    f = _coconut_match_set_name_f  #27 (line in Coconut source)

                    return FinalElem(f(x), g(y))  #27 (line in Coconut source)

            if not _coconut_match_check_0:  #28 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #28 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs):  #28 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #28 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[1]  #28 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, NoMoreElems):  #28 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is NoMoreElems and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, NoMoreElems, 'NoMoreElems', 1)  #28 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #28 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_8[0]  #28 (line in Coconut source)
                            if not _coconut_match_kwargs:  #28 (line in Coconut source)
                                _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)
                    y = _coconut_match_set_name_y  #28 (line in Coconut source)
                    g = _coconut_match_set_name_g  #28 (line in Coconut source)

                    return NoMoreElems(g(y))  #28 (line in Coconut source)


            if _coconut_match_check_0 is False:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bimap__[C, D]', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




    @_coconut_tco  #30 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[StreamElem[_coconut_typevar_B_0, _coconut_typevar_A_0], FinalElem[_coconut_typevar_B_0, _coconut_typevar_A_0], NoMoreElems[_coconut_typevar_B_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)
        return _coconut_tail_call_of(self.__bimap__)(ident, func)  #30 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #15 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyStreamElem = _coconut.class_named(_coconut_py_str('AnyStreamElem'))(_coconut_union_AnyStreamElem)  #15 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_StreamElem(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_A_0]):  #20 (line in Coconut source)
        __match_args__ = ('elem',)  #20 (line in Coconut source)
        def __new__(cls, elem: '_coconut_typevar_A_0') -> 'StreamElem[_coconut.typing.Any, _coconut_typevar_A_0]':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def elem(self) -> '_coconut_typevar_A_0':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_StreamElem(_coconut.NamedTuple("StreamElem", [("elem", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_A_0]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
class StreamElem(_coconut_union_AnyStreamElem[_coconut_typevar_B_0, _coconut_typevar_A_0], _coconut_data_fields_StreamElem[_coconut_typevar_B_0, _coconut_typevar_A_0], _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('elem',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        elem: _coconut_typevar_A_0  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elem,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elem',))  #20 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_FinalElem(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_A_0]):  #21 (line in Coconut source)
        __match_args__ = ('elem', 'trailers')  #21 (line in Coconut source)
        def __new__(cls, elem: '_coconut_typevar_A_0', trailers: '_coconut_typevar_B_0'):  #21 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def elem(self) -> '_coconut_typevar_A_0':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def trailers(self) -> '_coconut_typevar_B_0':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_FinalElem(_coconut.NamedTuple("FinalElem", [("elem", '_coconut_typevar_A_0'), ("trailers", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_A_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class FinalElem(_coconut_union_AnyStreamElem[_coconut_typevar_B_0, _coconut_typevar_A_0], _coconut_data_fields_FinalElem[_coconut_typevar_B_0, _coconut_typevar_A_0], _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('elem', 'trailers')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        elem: _coconut_typevar_A_0  #21 (line in Coconut source)
        trailers: _coconut_typevar_B_0  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elem, trailers,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elem', 'trailers'))  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_NoMoreElems(_coconut.typing.Tuple['_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('trailers',)  #22 (line in Coconut source)
        def __new__(cls, trailers: '_coconut_typevar_B_0') -> 'NoMoreElems[_coconut_typevar_B_0, _coconut.typing.Any]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def trailers(self) -> '_coconut_typevar_B_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_NoMoreElems(_coconut.NamedTuple("NoMoreElems", [("trailers", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class NoMoreElems(_coconut_union_AnyStreamElem[_coconut_typevar_B_0, _coconut_typevar_A_0], _coconut_data_fields_NoMoreElems[_coconut_typevar_B_0, _coconut_typevar_A_0], _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('trailers',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        trailers: _coconut_typevar_B_0  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trailers,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trailers',))  #22 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    AnyStreamElem: _coconut.typing.TypeAlias = _coconut.typing.Union[StreamElem[_coconut_typevar_B_0, _coconut_typevar_A_0], FinalElem[_coconut_typevar_B_0, _coconut_typevar_A_0], NoMoreElems[_coconut_typevar_B_0, _coconut_typevar_A_0]]  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_AnyStreamElem.__union_variants__ = (StreamElem, FinalElem, NoMoreElems)  #15 (line in Coconut source)
    _coconut_union_AnyStreamElem.__union__ = _coconut_union_AnyStreamElem  #15 (line in Coconut source)
    AnyStreamElem = _coconut_union_AnyStreamElem  #15 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def value(elem: AnyStreamElem[T.Any, _coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #33 (line in Coconut source)
        """
    value :: StreamElem b a -> Maybe a
    """  #33 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #33 (line in Coconut source)
            if _coconut.isinstance(elem, StreamElem) or _coconut.isinstance(elem, FinalElem) or _coconut.isinstance(elem, NoMoreElems):  #33 (line in Coconut source)
                pass  #33 (line in Coconut source)
            else:  #33 (line in Coconut source)
                _coconut.match_must_be_total(elem)  #33 (line in Coconut source)
        if _coconut.isinstance(elem, StreamElem):  #38 (line in Coconut source)
            _coconut_case_x_2 = elem.elem  #38 (line in Coconut source)
            return Just(_coconut_case_x_2)  #38 (line in Coconut source)
        if _coconut.isinstance(elem, FinalElem):  #39 (line in Coconut source)
            _coconut_case_x_3 = elem.elem  #39 (line in Coconut source)
            return Just(_coconut_case_x_3)  #39 (line in Coconut source)
        if _coconut.isinstance(elem, NoMoreElems):  #40 (line in Coconut source)
            return nothing  #40 (line in Coconut source)


        raise _coconut.NotImplementedError  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    @_coconut_match_params('1 elem')  #33 (line in Coconut source)
    def value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)
        """
    value :: StreamElem b a -> Maybe a
    """  #33 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #33 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
        if not _coconut_match_check_1:  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, StreamElem):  #38 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is StreamElem and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, StreamElem, 'StreamElem', 1)  #38 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #38 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_1 = True  #38 (line in Coconut source)
            if _coconut_match_check_1:  #38 (line in Coconut source)
                x = _coconut_match_set_name_x  #38 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #38 (line in Coconut source)

        if not _coconut_match_check_1:  #39 (line in Coconut source)
            if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, FinalElem):  #39 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is FinalElem and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, FinalElem, 'FinalElem', 2)  #39 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_1 = True  #39 (line in Coconut source)
            if _coconut_match_check_1:  #39 (line in Coconut source)
                x = _coconut_match_set_name_x  #39 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #39 (line in Coconut source)

        if not _coconut_match_check_1:  #40 (line in Coconut source)
            if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, NoMoreElems):  #40 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is NoMoreElems and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, NoMoreElems, 'NoMoreElems', 1)  #40 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_1 = True  #40 (line in Coconut source)
            if _coconut_match_check_1:  #40 (line in Coconut source)

                return nothing  #40 (line in Coconut source)



        if _coconut_match_check_1 is False:  #33 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def value[A]', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)




if TYPE_CHECKING:  #43 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #43 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def mapM_(func: _coconut.typing.Callable[[AnyStreamElem[_coconut_typevar_B_1, _coconut_typevar_A_2]], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_2], end: _coconut_typevar_B_1) -> T.Any:  #43 (line in Coconut source)
        """
    mapM_ :: Monad m => (StreamElem b a -> m ()) -> [a] -> b -> m ()
    -- each element, of which the last is known to be that
    """  #43 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #49 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 0:  #49 (line in Coconut source)
            return func(NoMoreElems(end))  #49 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #50 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 1:  #50 (line in Coconut source)
            _coconut_case_x_4 = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
            return func(FinalElem(_coconut_case_x_4, end))  #50 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #51 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) >= 1:  #51 (line in Coconut source)
            _coconut_case_x_5 = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(xs)[1:]  #51 (line in Coconut source)
            return (bind)(func(StreamElem(_coconut_case_x_5)), (lambda _: mapM_(func, _coconut_case_xs_0, end)))  #51 (line in Coconut source)
        return mapM_(func, T.cast(T.Any, list(xs)), end)  #52 (line in Coconut source)


else:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    @_coconut_match_params('0 func, xs, end', {"return": 'T.Any'})  #43 (line in Coconut source)
    def mapM_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        """
    mapM_ :: Monad m => (StreamElem b a -> m ()) -> [a] -> b -> m ()
    -- each element, of which the last is known to be that
    """  #43 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #43 (line in Coconut source)
        if not _coconut_match_check_2:  #49 (line in Coconut source)
            if not TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #49 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #49 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #49 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #49 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 0):  #49 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_16  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_2 = True  #49 (line in Coconut source)
                if _coconut_match_check_2:  #49 (line in Coconut source)
                    func = _coconut_match_set_name_func  #49 (line in Coconut source)
                    end = _coconut_match_set_name_end  #49 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #49 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [], end)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #49 (line in Coconut source)

                    return _coconut_tail_call_of(func)(NoMoreElems(end))  #49 (line in Coconut source)

        if not _coconut_match_check_2:  #50 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #50 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #50 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 1):  #50 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #50 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_18  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_2 = True  #50 (line in Coconut source)
                if _coconut_match_check_2:  #50 (line in Coconut source)
                    func = _coconut_match_set_name_func  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)
                    end = _coconut_match_set_name_end  #50 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #50 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [x], end)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)

                    return _coconut_tail_call_of(func)(FinalElem(x, end))  #50 (line in Coconut source)

        if not _coconut_match_check_2:  #51 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #51 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #51 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) >= 1):  #51 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_20  #51 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.list(_coconut_match_temp_19)[1:]  #51 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_21  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_2 = True  #51 (line in Coconut source)
                if _coconut_match_check_2:  #51 (line in Coconut source)
                    func = _coconut_match_set_name_func  #51 (line in Coconut source)
                    x = _coconut_match_set_name_x  #51 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #51 (line in Coconut source)
                    end = _coconut_match_set_name_end  #51 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #51 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [x] + xs, end)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(func(StreamElem(x)), (lambda _: mapM_(func, xs, end)))  #51 (line in Coconut source)

        if not _coconut_match_check_2:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #52 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #52 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #52 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_22  #52 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_23  #52 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_24  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_2 = True  #52 (line in Coconut source)
            if _coconut_match_check_2:  #52 (line in Coconut source)
                func = _coconut_match_set_name_func  #52 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #52 (line in Coconut source)
                end = _coconut_match_set_name_end  #52 (line in Coconut source)

                return _coconut_tail_call_of(mapM_)(func, T.cast(T.Any, list(xs)), end)  #52 (line in Coconut source)



        if _coconut_match_check_2 is False:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapM_[B, A]', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)




_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def forM_(  #55 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_3],  #56 (line in Coconut source)
    end: _coconut_typevar_B_2,  #57 (line in Coconut source)
    func: _coconut.typing.Callable[[AnyStreamElem[_coconut_typevar_B_2, _coconut_typevar_A_3]], T.Any]  #58 (line in Coconut source)
    ) -> T.Any:  #59 (line in Coconut source)
    """
    forM_ :: Monad m => [a] -> b -> (StreamElem b a -> m ()) -> m ()
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, xs, end)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #55 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def whileNext_(receive: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #66 (line in Coconut source)
    """
    whileNext_ :: Monad m => m (StreamElem b a) -> (a -> m ()) -> m b
    -- does something with each element, and gives what the stream ends with
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of((bind))(receive, _coconut_partial(_with_next, receive, func))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileNext_)  #66 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def _with_next(receive: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], elem: T.Any) -> T.Any:  #74 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #74 (line in Coconut source)
            if _coconut.isinstance(elem, StreamElem) or _coconut.isinstance(elem, FinalElem) or _coconut.isinstance(elem, NoMoreElems):  #74 (line in Coconut source)
                pass  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                _coconut.match_must_be_total(elem)  #74 (line in Coconut source)
        if _coconut.isinstance(elem, StreamElem):  #76 (line in Coconut source)
            _coconut_case_x_6 = elem.elem  #77 (line in Coconut source)
            return ((bind)(func(_coconut_case_x_6), (lambda _: (bind)(receive, _coconut_partial(_with_next, receive, func)))))  #77 (line in Coconut source)
        if _coconut.isinstance(elem, FinalElem):  #79 (line in Coconut source)
            _coconut_case_x_7 = elem.elem  #79 (line in Coconut source)
            _coconut_case_end_0 = elem.trailers  #79 (line in Coconut source)
            return (bind)(func(_coconut_case_x_7), (lambda _: pure(_coconut_case_end_0)))  #79 (line in Coconut source)
        if _coconut.isinstance(elem, NoMoreElems):  #80 (line in Coconut source)
            _coconut_case_end_1 = elem.trailers  #80 (line in Coconut source)
            return pure(_coconut_case_end_1)  #80 (line in Coconut source)


        raise _coconut.NotImplementedError  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('3 receive, func, elem', {"receive": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "elem": 'T.Any', "return": 'T.Any'})  #74 (line in Coconut source)
    def _with_next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        if not _coconut_match_check_3:  #76 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("receive" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                _coconut_match_set_name_receive = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #76 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, StreamElem):  #76 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is StreamElem and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, StreamElem, 'StreamElem', 1)  #76 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_3 = True  #76 (line in Coconut source)
            if _coconut_match_check_3:  #76 (line in Coconut source)
                receive = _coconut_match_set_name_receive  #76 (line in Coconut source)
                func = _coconut_match_set_name_func  #76 (line in Coconut source)
                x = _coconut_match_set_name_x  #76 (line in Coconut source)

                return _coconut_tail_call_of((bind))(func(x), (lambda _: (bind)(receive, _coconut_partial(_with_next, receive, func))))  #77 (line in Coconut source)

        if not _coconut_match_check_3:  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #79 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, FinalElem):  #79 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is FinalElem and _coconut.len(_coconut_match_temp_27) == 2 else _coconut_match_data_fields(_coconut_match_temp_27, FinalElem, 'FinalElem', 2)  #79 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28[0]  #79 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_28[1]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_3 = True  #79 (line in Coconut source)
            if _coconut_match_check_3:  #79 (line in Coconut source)
                func = _coconut_match_set_name_func  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)
                end = _coconut_match_set_name_end  #79 (line in Coconut source)

                return _coconut_tail_call_of((bind))(func(x), (lambda _: pure(end)))  #79 (line in Coconut source)

        if not _coconut_match_check_3:  #80 (line in Coconut source)
            if _coconut_match_args_len == 3:  #80 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, NoMoreElems):  #80 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is NoMoreElems and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, NoMoreElems, 'NoMoreElems', 1)  #80 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_30[0]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_3 = True  #80 (line in Coconut source)
            if _coconut_match_check_3:  #80 (line in Coconut source)
                end = _coconut_match_set_name_end  #80 (line in Coconut source)

                return _coconut_tail_call_of(pure)(end)  #80 (line in Coconut source)



        if _coconut_match_check_3 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_next', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




@_coconut_tco  #83 (line in Coconut source)
def collect(receive: T.Any) -> T.Any:  #83 (line in Coconut source)
    """
    collect :: Monad m => m (StreamElem b a) -> m ([a], b)
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_collected)(receive, ())  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _collected(receive: T.Any, before: T.Tuple[T.Any, ...]) -> T.Any:  #90 (line in Coconut source)
    return _coconut_tail_call_of((bind))(receive, _coconut_partial(_collecting, receive, before))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #90 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def _collecting(receive: T.Any, before: T.Tuple[T.Any, ...], elem: T.Any) -> T.Any:  #94 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #94 (line in Coconut source)
            if _coconut.isinstance(elem, StreamElem) or _coconut.isinstance(elem, FinalElem) or _coconut.isinstance(elem, NoMoreElems):  #94 (line in Coconut source)
                pass  #94 (line in Coconut source)
            else:  #94 (line in Coconut source)
                _coconut.match_must_be_total(elem)  #94 (line in Coconut source)
        if _coconut.isinstance(elem, StreamElem):  #96 (line in Coconut source)
            _coconut_case_x_8 = elem.elem  #96 (line in Coconut source)
            return _collected(receive, before + (_coconut_case_x_8,))  #96 (line in Coconut source)
        if _coconut.isinstance(elem, FinalElem):  #97 (line in Coconut source)
            _coconut_case_x_9 = elem.elem  #97 (line in Coconut source)
            _coconut_case_end_2 = elem.trailers  #97 (line in Coconut source)
            return pure(([*before, _coconut_case_x_9], _coconut_case_end_2))  #97 (line in Coconut source)
        if _coconut.isinstance(elem, NoMoreElems):  #98 (line in Coconut source)
            _coconut_case_end_3 = elem.trailers  #98 (line in Coconut source)
            return pure((list(before), _coconut_case_end_3))  #98 (line in Coconut source)


        raise _coconut.NotImplementedError  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params('3 receive, before, elem', {"receive": 'T.Any', "before": 'T.Tuple[T.Any, ...]', "elem": 'T.Any', "return": 'T.Any'})  #94 (line in Coconut source)
    def _collecting(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        if not _coconut_match_check_4:  #96 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("receive" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_receive = _coconut_match_args[0]  #96 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[1]  #96 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, StreamElem):  #96 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is StreamElem and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, StreamElem, 'StreamElem', 1)  #96 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32[0]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_4 = True  #96 (line in Coconut source)
            if _coconut_match_check_4:  #96 (line in Coconut source)
                receive = _coconut_match_set_name_receive  #96 (line in Coconut source)
                before = _coconut_match_set_name_before  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)

                return _coconut_tail_call_of(_collected)(receive, before + (x,))  #96 (line in Coconut source)

        if not _coconut_match_check_4:  #97 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs):  #97 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[1]  #97 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, FinalElem):  #97 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is FinalElem and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, FinalElem, 'FinalElem', 2)  #97 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_34[1]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_4 = True  #97 (line in Coconut source)
            if _coconut_match_check_4:  #97 (line in Coconut source)
                before = _coconut_match_set_name_before  #97 (line in Coconut source)
                x = _coconut_match_set_name_x  #97 (line in Coconut source)
                end = _coconut_match_set_name_end  #97 (line in Coconut source)

                return _coconut_tail_call_of(pure)(([*before, x], end))  #97 (line in Coconut source)

        if not _coconut_match_check_4:  #98 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs):  #98 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[1]  #98 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, NoMoreElems):  #98 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is NoMoreElems and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, NoMoreElems, 'NoMoreElems', 1)  #98 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_36[0]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_4 = True  #98 (line in Coconut source)
            if _coconut_match_check_4:  #98 (line in Coconut source)
                before = _coconut_match_set_name_before  #98 (line in Coconut source)
                end = _coconut_match_set_name_end  #98 (line in Coconut source)

                return _coconut_tail_call_of(pure)((list(before), end))  #98 (line in Coconut source)



        if _coconut_match_check_4 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _collecting', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




if TYPE_CHECKING:  #101 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def whenDefinitelyFinal(elem: AnyStreamElem[_coconut_typevar_B_3, T.Any], func: _coconut.typing.Callable[[_coconut_typevar_B_3], T.Any]) -> T.Any:  #101 (line in Coconut source)
        """
    whenDefinitelyFinal :: Applicative m => StreamElem b a -> (b -> m ()) -> m ()
    """  #101 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #101 (line in Coconut source)
            if _coconut.isinstance(elem, StreamElem) or _coconut.isinstance(elem, FinalElem) or _coconut.isinstance(elem, NoMoreElems):  #101 (line in Coconut source)
                pass  #101 (line in Coconut source)
            else:  #101 (line in Coconut source)
                _coconut.match_must_be_total(elem)  #101 (line in Coconut source)
        if _coconut.isinstance(elem, StreamElem):  #106 (line in Coconut source)
            return pure(())  #106 (line in Coconut source)
        if _coconut.isinstance(elem, FinalElem):  #107 (line in Coconut source)
            _coconut_case_end_4 = elem.trailers  #107 (line in Coconut source)
            return func(_coconut_case_end_4)  #107 (line in Coconut source)
        if _coconut.isinstance(elem, NoMoreElems):  #108 (line in Coconut source)
            _coconut_case_end_5 = elem.trailers  #108 (line in Coconut source)
            return func(_coconut_case_end_5)  #108 (line in Coconut source)


        raise _coconut.NotImplementedError  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('1 elem, func', {"return": 'T.Any'})  #101 (line in Coconut source)
    def whenDefinitelyFinal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """
    whenDefinitelyFinal :: Applicative m => StreamElem b a -> (b -> m ()) -> m ()
    """  #101 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #101 (line in Coconut source)
        if not _coconut_match_check_5:  #106 (line in Coconut source)
            if _coconut_match_args_len == 2:  #106 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, StreamElem):  #106 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is StreamElem and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, StreamElem, 'StreamElem', 1)  #106 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_5 = True  #106 (line in Coconut source)
            if _coconut_match_check_5:  #106 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #106 (line in Coconut source)

        if not _coconut_match_check_5:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, FinalElem):  #107 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is FinalElem and _coconut.len(_coconut_match_temp_39) == 2 else _coconut_match_data_fields(_coconut_match_temp_39, FinalElem, 'FinalElem', 2)  #107 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_40  #107 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_41[1]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_5 = True  #107 (line in Coconut source)
            if _coconut_match_check_5:  #107 (line in Coconut source)
                end = _coconut_match_set_name_end  #107 (line in Coconut source)
                func = _coconut_match_set_name_func  #107 (line in Coconut source)

                return _coconut_tail_call_of(func)(end)  #107 (line in Coconut source)

        if not _coconut_match_check_5:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #108 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, NoMoreElems):  #108 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is NoMoreElems and _coconut.len(_coconut_match_temp_42) == 1 else _coconut_match_data_fields(_coconut_match_temp_42, NoMoreElems, 'NoMoreElems', 1)  #108 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_43  #108 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_44[0]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_5 = True  #108 (line in Coconut source)
            if _coconut_match_check_5:  #108 (line in Coconut source)
                end = _coconut_match_set_name_end  #108 (line in Coconut source)
                func = _coconut_match_set_name_func  #108 (line in Coconut source)

                return _coconut_tail_call_of(func)(end)  #108 (line in Coconut source)



        if _coconut_match_check_5 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def whenDefinitelyFinal[B]', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)




__all__ = [  #111 (line in Coconut source)
    "AnyStreamElem",  #112 (line in Coconut source)
    "collect",  #113 (line in Coconut source)
    "forM_",  #114 (line in Coconut source)
    "mapM_",  #115 (line in Coconut source)
    "value",  #116 (line in Coconut source)
    "whenDefinitelyFinal",  #117 (line in Coconut source)
    "whileNext_"]  #118 (line in Coconut source)
