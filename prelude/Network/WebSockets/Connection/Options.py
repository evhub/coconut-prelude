#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa6da5c1c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Network/WebSockets/Connection/Options.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.WebSockets.Connection.Options: how a connection behaves.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.io import IO  #7 (line in Coconut source)


class _coconut_union_SizeLimit(_coconut.union_base):  #10 (line in Coconut source)
    """
    data SizeLimit = NoSizeLimit | SizeLimit Int64
    -- a Monoid, by whichever's smaller. In Haskell, the constructor is called
    --  SizeLimit too.
    """  #15 (line in Coconut source)
    __slots__ = ()  #10 (line in Coconut source)
    if TYPE_CHECKING:  #10 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoSizeLimit], _coconut.typing.Type[AtMost]], ...]]'  #10 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SizeLimit]]'  #10 (line in Coconut source)
    else:  #10 (line in Coconut source)
        _coconut_union_variants = ('NoSizeLimit', 'AtMost')  #10 (line in Coconut source)

    if TYPE_CHECKING:  #20 (line in Coconut source)
        def __mappend__(self: SizeLimit, other: SizeLimit) -> SizeLimit:  # pyright: ignore[reportGeneralTypeIssues]  #20 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #20 (line in Coconut source)
                if _coconut.isinstance(self, NoSizeLimit):  #20 (line in Coconut source)
                    pass  #20 (line in Coconut source)
                elif _coconut.isinstance(self, AtMost):  #20 (line in Coconut source)
                    _coconut.match_unhandled(self)  #20 (line in Coconut source)
                    if _coconut.isinstance(other, NoSizeLimit) or _coconut.isinstance(other, AtMost):  #20 (line in Coconut source)
                        pass  #20 (line in Coconut source)
                    else:  #20 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #20 (line in Coconut source)
                else:  #20 (line in Coconut source)
                    _coconut.match_unhandled(self)  #20 (line in Coconut source)
                    if _coconut.isinstance(other, NoSizeLimit):  #20 (line in Coconut source)
                        pass  #20 (line in Coconut source)
                    else:  #20 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #20 (line in Coconut source)
            if _coconut.isinstance(self, NoSizeLimit):  #22 (line in Coconut source)
                return other  #22 (line in Coconut source)
            if _coconut.isinstance(other, NoSizeLimit):  #23 (line in Coconut source)
                return self  #23 (line in Coconut source)
            if _coconut.isinstance(self, AtMost) and _coconut.isinstance(other, AtMost):  #24 (line in Coconut source)
                size = self.size  #24 (line in Coconut source)
                other_size = other.size  #24 (line in Coconut source)
                return AtMost(min(size, other_size))  #24 (line in Coconut source)

            raise _coconut.NotImplementedError  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'SizeLimit', "return": 'SizeLimit'}, classdict=_coconut.locals())  #20 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #20 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #20 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #20 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #20 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #20 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #20 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #20 (line in Coconut source)
            if not _coconut_match_check_0:  #22 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #22 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #22 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #22 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #22 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, NoSizeLimit):  #22 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is NoSizeLimit and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, NoSizeLimit, 'NoSizeLimit', 0)  #22 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_1  #22 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #22 (line in Coconut source)
                            if not _coconut_match_kwargs:  #22 (line in Coconut source)
                                _coconut_match_check_0 = True  #22 (line in Coconut source)
                if _coconut_match_check_0:  #22 (line in Coconut source)
                    other = _coconut_match_set_name_other  #22 (line in Coconut source)

                    return other  #22 (line in Coconut source)

            if not _coconut_match_check_0:  #23 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #23 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #23 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #23 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #23 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, NoSizeLimit):  #23 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is NoSizeLimit and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, NoSizeLimit, 'NoSizeLimit', 0)  #23 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #23 (line in Coconut source)
                            if not _coconut_match_kwargs:  #23 (line in Coconut source)
                                _coconut_match_check_0 = True  #23 (line in Coconut source)
                if _coconut_match_check_0:  #23 (line in Coconut source)
                    self = _coconut_match_set_name_self  #23 (line in Coconut source)

                    return self  #23 (line in Coconut source)

            if not _coconut_match_check_0:  #24 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #24 (line in Coconut source)
                if _coconut_match_args_len == 2:  #24 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #24 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #24 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_5, AtMost)) and (_coconut.isinstance(_coconut_match_temp_6, AtMost)):  #24 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is AtMost and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, AtMost, 'AtMost', 1)  #24 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is AtMost and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, AtMost, 'AtMost', 1)  #24 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #24 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_7[0]  #24 (line in Coconut source)
                            _coconut_match_set_name_other_size = _coconut_match_temp_8[0]  #24 (line in Coconut source)
                            if not _coconut_match_kwargs:  #24 (line in Coconut source)
                                _coconut_match_check_0 = True  #24 (line in Coconut source)
                if _coconut_match_check_0:  #24 (line in Coconut source)
                    size = _coconut_match_set_name_size  #24 (line in Coconut source)
                    other_size = _coconut_match_set_name_other_size  #24 (line in Coconut source)

                    return AtMost(min(size, other_size))  #24 (line in Coconut source)


            if _coconut_match_check_0 is False:  #20 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #20 (line in Coconut source)




    @staticmethod  #26 (line in Coconut source)
    def __mempty__() -> SizeLimit:  #27 (line in Coconut source)
        return NoSizeLimit()  #27 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #10 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SizeLimit = _coconut.class_named(_coconut_py_str('SizeLimit'))(_coconut_union_SizeLimit)  #10 (line in Coconut source)
class NoSizeLimit(_coconut_union_SizeLimit, _coconut.collections.namedtuple("NoSizeLimit", ()), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

class AtMost(_coconut_union_SizeLimit, _coconut.NamedTuple("AtMost", [("size", 'int')]), _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('size',)  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        size: int  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #17 (line in Coconut source)

if TYPE_CHECKING:  #10 (line in Coconut source)
    SizeLimit = NoSizeLimit | AtMost  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    _coconut_union_SizeLimit.__union_variants__ = (NoSizeLimit, AtMost)  #10 (line in Coconut source)
    _coconut_union_SizeLimit.__union__ = _coconut_union_SizeLimit  #10 (line in Coconut source)
    SizeLimit = _coconut_union_SizeLimit  #10 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    def atMostSizeLimit(size: int, limit: SizeLimit) -> bool:  #30 (line in Coconut source)
        """
    atMostSizeLimit :: Int64 -> SizeLimit -> Bool
    """  #30 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #30 (line in Coconut source)
            if _coconut.isinstance(limit, NoSizeLimit) or _coconut.isinstance(limit, AtMost):  #30 (line in Coconut source)
                pass  #30 (line in Coconut source)
            else:  #30 (line in Coconut source)
                _coconut.match_must_be_total(limit)  #30 (line in Coconut source)
        if _coconut.isinstance(limit, NoSizeLimit):  #35 (line in Coconut source)
            return True  #35 (line in Coconut source)
        if _coconut.isinstance(limit, AtMost):  #36 (line in Coconut source)
            _coconut_case_limit_0 = limit.size  #36 (line in Coconut source)
            return size <= _coconut_case_limit_0  #36 (line in Coconut source)


        raise _coconut.NotImplementedError  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    @_coconut_match_params('2 size, limit', {"size": 'int', "limit": 'SizeLimit', "return": 'bool'})  #30 (line in Coconut source)
    def atMostSizeLimit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)
        """
    atMostSizeLimit :: Int64 -> SizeLimit -> Bool
    """  #30 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #30 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
        if not _coconut_match_check_1:  #35 (line in Coconut source)
            if _coconut_match_args_len == 2:  #35 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, NoSizeLimit):  #35 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is NoSizeLimit and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, NoSizeLimit, 'NoSizeLimit', 0)  #35 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_1 = True  #35 (line in Coconut source)
            if _coconut_match_check_1:  #35 (line in Coconut source)

                return True  #35 (line in Coconut source)

        if not _coconut_match_check_1:  #36 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("size" not in _coconut_match_kwargs):  #36 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[0]  #36 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #36 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, AtMost):  #36 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is AtMost and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, AtMost, 'AtMost', 1)  #36 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #36 (line in Coconut source)
                        _coconut_match_set_name_limit = _coconut_match_temp_12[0]  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_1 = True  #36 (line in Coconut source)
            if _coconut_match_check_1:  #36 (line in Coconut source)
                size = _coconut_match_set_name_size  #36 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #36 (line in Coconut source)

                return size <= limit  #36 (line in Coconut source)



        if _coconut_match_check_1 is False:  #30 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def atMostSizeLimit', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)




class PermessageDeflate(_coconut.NamedTuple("PermessageDeflate", [("serverNoContextTakeover", 'bool'), ("clientNoContextTakeover", 'bool'), ("serverMaxWindowBits", 'int'), ("clientMaxWindowBits", 'int'), ("pdCompressionLevel", 'int')])):  #39 (line in Coconut source)
    """
    data PermessageDeflate = PermessageDeflate {serverNoContextTakeover :: Bool, clientNoContextTakeover :: Bool, serverMaxWindowBits :: Int, clientMaxWindowBits :: Int, pdCompressionLevel :: Int}
    -- how to compress messages: without context takeover, each is compressed
    --  by itself, which takes less memory but doesn't compress as much
    """  #50 (line in Coconut source)


    #: defaultPermessageDeflate :: PermessageDeflate
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('serverNoContextTakeover', 'clientNoContextTakeover', 'serverMaxWindowBits', 'clientMaxWindowBits', 'pdCompressionLevel')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        serverNoContextTakeover: bool  #39 (line in Coconut source)
        clientNoContextTakeover: bool  #39 (line in Coconut source)
        serverMaxWindowBits: int  #39 (line in Coconut source)
        clientMaxWindowBits: int  #39 (line in Coconut source)
        pdCompressionLevel: int  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (serverNoContextTakeover, clientNoContextTakeover, serverMaxWindowBits, clientMaxWindowBits, pdCompressionLevel,) = _coconut.data_field_getters(5)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    def __new__(cls,  #39 (line in Coconut source)
        serverNoContextTakeover: bool=False,  #40 (line in Coconut source)
        clientNoContextTakeover: bool=False,  #41 (line in Coconut source)
        serverMaxWindowBits: int=15,  #42 (line in Coconut source)
        clientMaxWindowBits: int=15,  #43 (line in Coconut source)
        pdCompressionLevel: int=8):  #44 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (serverNoContextTakeover, clientNoContextTakeover, serverMaxWindowBits, clientMaxWindowBits, pdCompressionLevel))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #39 (line in Coconut source)
        _field_defaults = {"serverNoContextTakeover": __new__.__defaults__[0], "clientNoContextTakeover": __new__.__defaults__[1], "serverMaxWindowBits": __new__.__defaults__[2], "clientMaxWindowBits": __new__.__defaults__[3], "pdCompressionLevel": __new__.__defaults__[4]}  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('serverNoContextTakeover', 'clientNoContextTakeover', 'serverMaxWindowBits', 'clientMaxWindowBits', 'pdCompressionLevel'))  #39 (line in Coconut source)

defaultPermessageDeflate: PermessageDeflate = PermessageDeflate()  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


class _coconut_union_CompressionOptions(_coconut.union_base):  #57 (line in Coconut source)
    """
    data CompressionOptions = NoCompression | PermessageDeflateCompression PermessageDeflate
    """  #60 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoCompression], _coconut.typing.Type[PermessageDeflateCompression]], ...]]'  #57 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CompressionOptions]]'  #57 (line in Coconut source)
    else:  #57 (line in Coconut source)
        _coconut_union_variants = ('NoCompression', 'PermessageDeflateCompression')  #57 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CompressionOptions = _coconut.class_named(_coconut_py_str('CompressionOptions'))(_coconut_union_CompressionOptions)  #57 (line in Coconut source)
class NoCompression(_coconut_union_CompressionOptions, _coconut.collections.namedtuple("NoCompression", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

class PermessageDeflateCompression(_coconut_union_CompressionOptions, _coconut.NamedTuple("PermessageDeflateCompression", [("deflate", 'PermessageDeflate')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('deflate',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        deflate: PermessageDeflate  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (deflate,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('deflate',))  #62 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    CompressionOptions = NoCompression | PermessageDeflateCompression  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    _coconut_union_CompressionOptions.__union_variants__ = (NoCompression, PermessageDeflateCompression)  #57 (line in Coconut source)
    _coconut_union_CompressionOptions.__union__ = _coconut_union_CompressionOptions  #57 (line in Coconut source)
    CompressionOptions = _coconut_union_CompressionOptions  #57 (line in Coconut source)

class ConnectionOptions(_coconut.NamedTuple("ConnectionOptions", [("connectionOnPong", 'IO[T.Any]'), ("connectionTimeout", 'int'), ("connectionCompressionOptions", 'CompressionOptions'), ("connectionStrictUnicode", 'bool'), ("connectionFramePayloadSizeLimit", 'SizeLimit'), ("connectionMessageDataSizeLimit", 'SizeLimit')])):  #65 (line in Coconut source)
    """
    data ConnectionOptions = ConnectionOptions {connectionOnPong :: IO (), connectionTimeout :: Int, connectionCompressionOptions :: CompressionOptions, connectionStrictUnicode :: Bool, connectionFramePayloadSizeLimit :: SizeLimit, connectionMessageDataSizeLimit :: SizeLimit}
    -- what to do for each pong; how many seconds a client waits to connect;
    --  whether a server compresses messages for clients that ask it to;
    --  whether to check that text is UTF-8 as soon as it's received; and how
    --  large a frame (a part of a message) and a message can be, which a
    --  server for just anyone should limit
    """  #80 (line in Coconut source)


    #: defaultConnectionOptions :: ConnectionOptions
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('connectionOnPong', 'connectionTimeout', 'connectionCompressionOptions', 'connectionStrictUnicode', 'connectionFramePayloadSizeLimit', 'connectionMessageDataSizeLimit')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        connectionOnPong: IO[T.Any]  #65 (line in Coconut source)
        connectionTimeout: int  #65 (line in Coconut source)
        connectionCompressionOptions: CompressionOptions  #65 (line in Coconut source)
        connectionStrictUnicode: bool  #65 (line in Coconut source)
        connectionFramePayloadSizeLimit: SizeLimit  #65 (line in Coconut source)
        connectionMessageDataSizeLimit: SizeLimit  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connectionOnPong, connectionTimeout, connectionCompressionOptions, connectionStrictUnicode, connectionFramePayloadSizeLimit, connectionMessageDataSizeLimit,) = _coconut.data_field_getters(6)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    def __new__(cls,  #65 (line in Coconut source)
        connectionOnPong: IO[T.Any]=IO.__pure__(()),  #66 (line in Coconut source)
        connectionTimeout: int=30,  #67 (line in Coconut source)
        connectionCompressionOptions: CompressionOptions=NoCompression(),  #68 (line in Coconut source)
        connectionStrictUnicode: bool=False,  #69 (line in Coconut source)
        connectionFramePayloadSizeLimit: SizeLimit=NoSizeLimit(),  #70 (line in Coconut source)
        connectionMessageDataSizeLimit: SizeLimit=NoSizeLimit()):  #71 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (connectionOnPong, connectionTimeout, connectionCompressionOptions, connectionStrictUnicode, connectionFramePayloadSizeLimit, connectionMessageDataSizeLimit))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #65 (line in Coconut source)
        _field_defaults = {"connectionOnPong": __new__.__defaults__[0], "connectionTimeout": __new__.__defaults__[1], "connectionCompressionOptions": __new__.__defaults__[2], "connectionStrictUnicode": __new__.__defaults__[3], "connectionFramePayloadSizeLimit": __new__.__defaults__[4], "connectionMessageDataSizeLimit": __new__.__defaults__[5]}  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connectionOnPong', 'connectionTimeout', 'connectionCompressionOptions', 'connectionStrictUnicode', 'connectionFramePayloadSizeLimit', 'connectionMessageDataSizeLimit'))  #65 (line in Coconut source)

defaultConnectionOptions: ConnectionOptions = ConnectionOptions()  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)


__all__ = [  #87 (line in Coconut source)
    "SizeLimit",  #88 (line in Coconut source)
    "atMostSizeLimit",  #89 (line in Coconut source)
    "PermessageDeflate",  #90 (line in Coconut source)
    "defaultPermessageDeflate",  #91 (line in Coconut source)
    "CompressionOptions",  #92 (line in Coconut source)
    "ConnectionOptions",  #93 (line in Coconut source)
    "defaultConnectionOptions",  #94 (line in Coconut source)
    "NoSizeLimit",  #95 (line in Coconut source)
    "AtMost",  #96 (line in Coconut source)
    "NoCompression",  #97 (line in Coconut source)
    "PermessageDeflateCompression"]  #98 (line in Coconut source)
