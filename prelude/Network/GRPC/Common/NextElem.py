#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9b693948

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/GRPC/Common/NextElem.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Common.NextElem (the grapesy package): what's next in a stream
of messages, if anything is. Its functions have names that others have too, so
import them by name:

    from prelude.Network.GRPC.Common.NextElem import mapM_ as sendEach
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
from prelude.Network.GRPC.Common.StreamElem import AnyStreamElem  #12 (line in Coconut source)
from prelude.Network.GRPC.Common.StreamElem import NoMoreElems  #12 (line in Coconut source)
from prelude.Network.GRPC.Common.StreamElem import StreamElem  #12 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_AnyNextElem: 'AnyNextElem[_coconut.typing.Any]'  #17 (line in Coconut source)
class _coconut_union_AnyNextElem(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
    """
    data NextElem a = NoNextElem | NextElem a
    """  #20 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_AnyNextElem[_coconut.typing.Any]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyNextElem[_coconut.typing.Any]]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('NoNextElem', 'NextElem')  #17 (line in Coconut source)

    if TYPE_CHECKING:  #24 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[NoNextElem[_coconut_typevar_A_0], NextElem[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]) -> AnyNextElem[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #24 (line in Coconut source)
                if _coconut.isinstance(self, NoNextElem) or _coconut.isinstance(self, NextElem):  #24 (line in Coconut source)
                    pass  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #24 (line in Coconut source)
            if _coconut.isinstance(self, NoNextElem):  #26 (line in Coconut source)
                return NoNextElem()  #26 (line in Coconut source)
            if _coconut.isinstance(self, NextElem):  #27 (line in Coconut source)
                x = self.elem  #27 (line in Coconut source)
                return NextElem(func(x))  #27 (line in Coconut source)


            raise _coconut.NotImplementedError  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #24 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #24 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            if not _coconut_match_check_0:  #26 (line in Coconut source)
                if _coconut_match_args_len == 2:  #26 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, NoNextElem):  #26 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is NoNextElem and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, NoNextElem, 'NoNextElem', 0)  #26 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)

                    return NoNextElem()  #26 (line in Coconut source)

            if not _coconut_match_check_0:  #27 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #27 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #27 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, NextElem):  #27 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is NextElem and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, NextElem, 'NextElem', 1)  #27 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_3  #27 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #27 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    x = _coconut_match_set_name_x  #27 (line in Coconut source)
                    func = _coconut_match_set_name_func  #27 (line in Coconut source)

                    return NextElem(func(x))  #27 (line in Coconut source)



            if _coconut_match_check_0 is False:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #17 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyNextElem = _coconut.class_named(_coconut_py_str('AnyNextElem'))(_coconut_union_AnyNextElem)  #17 (line in Coconut source)
class NoNextElem(_coconut_union_AnyNextElem[_coconut_typevar_A_0], _coconut.collections.namedtuple("NoNextElem", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_NextElem(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('elem',)  #22 (line in Coconut source)
        def __new__(cls, elem: '_coconut_typevar_A_0'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def elem(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_NextElem(_coconut.NamedTuple("NextElem", [("elem", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class NextElem(_coconut_union_AnyNextElem[_coconut_typevar_A_0], _coconut_data_fields_NextElem[_coconut_typevar_A_0], _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('elem',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        elem: _coconut_typevar_A_0  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elem,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elem',))  #22 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    AnyNextElem: _coconut.typing.TypeAlias = _coconut.typing.Union[NoNextElem[_coconut_typevar_A_0], NextElem[_coconut_typevar_A_0]]  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_AnyNextElem.__union_variants__ = (NoNextElem, NextElem)  #17 (line in Coconut source)
    _coconut_union_AnyNextElem.__union__ = _coconut_union_AnyNextElem  #17 (line in Coconut source)
    AnyNextElem = _coconut_union_AnyNextElem  #17 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #30 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def toStreamElem(end: _coconut_typevar_B_1, elem: AnyNextElem[_coconut_typevar_A_1]) -> AnyStreamElem[_coconut_typevar_B_1, _coconut_typevar_A_1]:  #30 (line in Coconut source)
        """
    toStreamElem :: b -> NextElem a -> StreamElem b a
    """  #30 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #30 (line in Coconut source)
            if _coconut.isinstance(elem, NoNextElem) or _coconut.isinstance(elem, NextElem):  #30 (line in Coconut source)
                pass  #30 (line in Coconut source)
            else:  #30 (line in Coconut source)
                _coconut.match_must_be_total(elem)  #30 (line in Coconut source)
        if _coconut.isinstance(elem, NoNextElem):  #35 (line in Coconut source)
            return NoMoreElems(end)  #35 (line in Coconut source)
        if _coconut.isinstance(elem, NextElem):  #36 (line in Coconut source)
            x = elem.elem  #36 (line in Coconut source)
            return StreamElem(x)  #36 (line in Coconut source)


        raise _coconut.NotImplementedError  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    @_coconut_match_params('2 end, elem')  #30 (line in Coconut source)
    def toStreamElem(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)
        """
    toStreamElem :: b -> NextElem a -> StreamElem b a
    """  #30 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #30 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
        if not _coconut_match_check_1:  #35 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("end" not in _coconut_match_kwargs):  #35 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #35 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, NoNextElem):  #35 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is NoNextElem and _coconut.len(_coconut_match_temp_5) == 0 else _coconut_match_data_fields(_coconut_match_temp_5, NoNextElem, 'NoNextElem', 0)  #35 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_1 = True  #35 (line in Coconut source)
            if _coconut_match_check_1:  #35 (line in Coconut source)
                end = _coconut_match_set_name_end  #35 (line in Coconut source)

                return _coconut_tail_call_of(NoMoreElems)(end)  #35 (line in Coconut source)

        if not _coconut_match_check_1:  #36 (line in Coconut source)
            if _coconut_match_args_len == 2:  #36 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #36 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, NextElem):  #36 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is NextElem and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, NextElem, 'NextElem', 1)  #36 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #36 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_1 = True  #36 (line in Coconut source)
            if _coconut_match_check_1:  #36 (line in Coconut source)
                x = _coconut_match_set_name_x  #36 (line in Coconut source)

                return _coconut_tail_call_of(StreamElem)(x)  #36 (line in Coconut source)



        if _coconut_match_check_1 is False:  #30 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toStreamElem[B, A]', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)




if TYPE_CHECKING:  #39 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def mapM_(func: _coconut.typing.Callable[[AnyNextElem[_coconut_typevar_A_2]], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> T.Any:  #39 (line in Coconut source)
        """
    mapM_ :: Monad m => (NextElem a -> m ()) -> [a] -> m ()
    -- each element, and then that there are no more
    """  #39 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #45 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 0:  #45 (line in Coconut source)
            return func(NoNextElem())  #45 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #46 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) >= 1:  #46 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(xs)[1:]  #46 (line in Coconut source)
            return (bind)(func(NextElem(x)), (lambda _: mapM_(func, _coconut_case_xs_0)))  #46 (line in Coconut source)
        return mapM_(func, T.cast(T.Any, list(xs)))  #47 (line in Coconut source)


else:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"return": 'T.Any'})  #39 (line in Coconut source)
    def mapM_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)
        """
    mapM_ :: Monad m => (NextElem a -> m ()) -> [a] -> m ()
    -- each element, and then that there are no more
    """  #39 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #39 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
        if not _coconut_match_check_2:  #45 (line in Coconut source)
            if not TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #45 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #45 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #45 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #45 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #45 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 0):  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_2 = True  #45 (line in Coconut source)
                if _coconut_match_check_2:  #45 (line in Coconut source)
                    func = _coconut_match_set_name_func  #45 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #45 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)

                    return _coconut_tail_call_of(func)(NoNextElem())  #45 (line in Coconut source)

        if not _coconut_match_check_2:  #46 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #46 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #46 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #46 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #46 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) >= 1):  #46 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #46 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut.list(_coconut_match_temp_10)[1:]  #46 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_11  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_2 = True  #46 (line in Coconut source)
                if _coconut_match_check_2:  #46 (line in Coconut source)
                    func = _coconut_match_set_name_func  #46 (line in Coconut source)
                    x = _coconut_match_set_name_x  #46 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #46 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #46 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [x] + xs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #46 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(func(NextElem(x)), (lambda _: mapM_(func, xs)))  #46 (line in Coconut source)

        if not _coconut_match_check_2:  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #47 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #47 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #47 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_13  #47 (line in Coconut source)
                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                    _coconut_match_check_2 = True  #47 (line in Coconut source)
            if _coconut_match_check_2:  #47 (line in Coconut source)
                func = _coconut_match_set_name_func  #47 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #47 (line in Coconut source)

                return _coconut_tail_call_of(mapM_)(func, T.cast(T.Any, list(xs)))  #47 (line in Coconut source)



        if _coconut_match_check_2 is False:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapM_[A]', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def forM_(xs: _coconut.typing.Iterable[_coconut_typevar_A_3], func: _coconut.typing.Callable[[AnyNextElem[_coconut_typevar_A_3]], T.Any]) -> T.Any:  #50 (line in Coconut source)
    """
    forM_ :: Monad m => [a] -> (NextElem a -> m ()) -> m ()
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, xs)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def whileNext_(receive: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #57 (line in Coconut source)
    """
    whileNext_ :: Monad m => m (NextElem a) -> (a -> m ()) -> m ()
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of((bind))(receive, _coconut_partial(_with_next, receive, func))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileNext_)  #57 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def _with_next(receive: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], elem: T.Any) -> T.Any:  #64 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #64 (line in Coconut source)
            if _coconut.isinstance(elem, NoNextElem) or _coconut.isinstance(elem, NextElem):  #64 (line in Coconut source)
                pass  #64 (line in Coconut source)
            else:  #64 (line in Coconut source)
                _coconut.match_must_be_total(elem)  #64 (line in Coconut source)
        if _coconut.isinstance(elem, NoNextElem):  #66 (line in Coconut source)
            return pure(())  #66 (line in Coconut source)
        if _coconut.isinstance(elem, NextElem):  #67 (line in Coconut source)
            x = elem.elem  #68 (line in Coconut source)
            return ((bind)(func(x), (lambda _: (bind)(receive, _coconut_partial(_with_next, receive, func)))))  #68 (line in Coconut source)


        raise _coconut.NotImplementedError  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('3 receive, func, elem', {"receive": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "elem": 'T.Any', "return": 'T.Any'})  #64 (line in Coconut source)
    def _with_next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        if not _coconut_match_check_3:  #66 (line in Coconut source)
            if _coconut_match_args_len == 3:  #66 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, NoNextElem):  #66 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is NoNextElem and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, NoNextElem, 'NoNextElem', 0)  #66 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_3 = True  #66 (line in Coconut source)
            if _coconut_match_check_3:  #66 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #66 (line in Coconut source)

        if not _coconut_match_check_3:  #67 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("receive" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                _coconut_match_set_name_receive = _coconut_match_args[0]  #67 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #67 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NextElem):  #67 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is NextElem and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, NextElem, 'NextElem', 1)  #67 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_3 = True  #67 (line in Coconut source)
            if _coconut_match_check_3:  #67 (line in Coconut source)
                receive = _coconut_match_set_name_receive  #67 (line in Coconut source)
                func = _coconut_match_set_name_func  #67 (line in Coconut source)
                x = _coconut_match_set_name_x  #67 (line in Coconut source)

                return _coconut_tail_call_of((bind))(func(x), (lambda _: (bind)(receive, _coconut_partial(_with_next, receive, func))))  #68 (line in Coconut source)



        if _coconut_match_check_3 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_next', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




@_coconut_tco  #72 (line in Coconut source)
def collect(receive: T.Any) -> T.Any:  #72 (line in Coconut source)
    """
    collect :: Monad m => m (NextElem a) -> m [a]
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_collected)(receive, ())  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _collected(receive: T.Any, before: T.Tuple[T.Any, ...]) -> T.Any:  #79 (line in Coconut source)
    return _coconut_tail_call_of((bind))(receive, _coconut_partial(_collecting, receive, before))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #79 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _collecting(receive: T.Any, before: T.Tuple[T.Any, ...], elem: T.Any) -> T.Any:  #83 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #83 (line in Coconut source)
            if _coconut.isinstance(elem, NoNextElem) or _coconut.isinstance(elem, NextElem):  #83 (line in Coconut source)
                pass  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                _coconut.match_must_be_total(elem)  #83 (line in Coconut source)
        if _coconut.isinstance(elem, NoNextElem):  #85 (line in Coconut source)
            return pure(list(before))  #85 (line in Coconut source)
        if _coconut.isinstance(elem, NextElem):  #86 (line in Coconut source)
            x = elem.elem  #86 (line in Coconut source)
            return _collected(receive, before + (x,))  #86 (line in Coconut source)


        raise _coconut.NotImplementedError  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('3 receive, before, elem', {"receive": 'T.Any', "before": 'T.Tuple[T.Any, ...]', "elem": 'T.Any', "return": 'T.Any'})  #83 (line in Coconut source)
    def _collecting(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if not _coconut_match_check_4:  #85 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("before" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[1]  #85 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, NoNextElem):  #85 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is NoNextElem and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, NoNextElem, 'NoNextElem', 0)  #85 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_4 = True  #85 (line in Coconut source)
            if _coconut_match_check_4:  #85 (line in Coconut source)
                before = _coconut_match_set_name_before  #85 (line in Coconut source)

                return _coconut_tail_call_of(pure)(list(before))  #85 (line in Coconut source)

        if not _coconut_match_check_4:  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("receive" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                _coconut_match_set_name_receive = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[1]  #86 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, NextElem):  #86 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is NextElem and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, NextElem, 'NextElem', 1)  #86 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_4 = True  #86 (line in Coconut source)
            if _coconut_match_check_4:  #86 (line in Coconut source)
                receive = _coconut_match_set_name_receive  #86 (line in Coconut source)
                before = _coconut_match_set_name_before  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)

                return _coconut_tail_call_of(_collected)(receive, before + (x,))  #86 (line in Coconut source)



        if _coconut_match_check_4 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _collecting', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




__all__ = [  #89 (line in Coconut source)
    "AnyNextElem",  #90 (line in Coconut source)
    "collect",  #91 (line in Coconut source)
    "forM_",  #92 (line in Coconut source)
    "mapM_",  #93 (line in Coconut source)
    "NoNextElem",  #94 (line in Coconut source)
    "toStreamElem",  #95 (line in Coconut source)
    "whileNext_"]  #96 (line in Coconut source)
