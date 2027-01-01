#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe3890018

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Machine/Pipe.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Pipe: machines that send things both ways, like the proxies of
Pipes. (Pipes itself is prelude.Pipes.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.Data.Machine.Plan import PlanT  #9 (line in Coconut source)
from prelude.Data.Machine.Plan import awaits  #9 (line in Coconut source)
from prelude.Data.Machine.Plan import construct  #9 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #10 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #10 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #10 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #10 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #10 (line in Coconut source)
from prelude.Data.Machine.Type import acting  #10 (line in Coconut source)
from prelude.Data.Machine.Type import force  #10 (line in Coconut source)
from prelude.Data.Machine.Type import runT  #10 (line in Coconut source)
from prelude.Data.Machine.Type import runT_  #10 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #10 (line in Coconut source)


class _coconut_union_Exchange(_coconut.union_base):  #24 (line in Coconut source)
    """
    data Exchange a' a b' b c where
        Request :: a' -> Exchange a' a b' b a
        Respond :: b -> Exchange a' a b' b b'
    -- what a Proxy asks for: something from upstream, or from downstream
    """  #30 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Request], _coconut.typing.Type[Respond]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Exchange]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('Request', 'Respond')  #24 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Exchange = _coconut.class_named(_coconut_py_str('Exchange'))(_coconut_union_Exchange)  #24 (line in Coconut source)
class Request(_coconut_union_Exchange, _coconut.NamedTuple("Request", [("x", 'T.Any')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('x',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        x: T.Any  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #31 (line in Coconut source)
class Respond(_coconut_union_Exchange, _coconut.NamedTuple("Respond", [("x", 'T.Any')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('x',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        x: T.Any  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #32 (line in Coconut source)


#: type Proxy a' a b' b m c = MachineT m (Exchange a' a b' b) c
if TYPE_CHECKING:  #24 (line in Coconut source)
    Exchange: _coconut.typing.TypeAlias = Request | Respond  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union_Exchange.__union_variants__ = (Request, Respond)  #24 (line in Coconut source)
    _coconut_union_Exchange.__union__ = _coconut_union_Exchange  #24 (line in Coconut source)
    Exchange = _coconut_union_Exchange  #24 (line in Coconut source)

_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    Proxy = _coconut.TypeAliasType("Proxy", 'MachineT[Exchange, _coconut_typevar_C_0]', type_params=(_coconut_typevar_C_0,))  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    Proxy = _coconut_type_alias('Proxy', 'MachineT[Exchange, _coconut_typevar_C_0]', _coconut.globals(), None, None, (_coconut_typevar_C_0,))  #36 (line in Coconut source)

if TYPE_CHECKING:  #37 (line in Coconut source)
    _M = _coconut.TypeAliasType("_M", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _M = _coconut_type_alias('_M', 'MachineT[T.Any, T.Any]', _coconut.globals())  #37 (line in Coconut source)



@_coconut_tco  #40 (line in Coconut source)
def request(x: T.Any) -> PlanT[Exchange, T.Any, T.Any]:  #40 (line in Coconut source)
    """
    request :: a' -> PlanT (Exchange a' a y' y) o m a
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(awaits)(Request(x))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(request)  #40 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def respond(x: T.Any) -> PlanT[Exchange, T.Any, T.Any]:  #47 (line in Coconut source)
    """
    respond :: a -> PlanT (Exchange x' x a' a) o m a'
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(awaits)(Respond(x))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond)  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def push(x: T.Any) -> MachineT[Exchange, T.Any]:  #54 (line in Coconut source)
    """
    push :: Monad m => a -> Proxy a' a a' a m r
    """  #57 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def _coconut_where_go_0(x: T.Any) -> T.Any:  #58 (line in Coconut source)
        return _coconut_tail_call_of((bind))((bind)(respond(x), request), (lambda y: _coconut_where_go_0(y)))  #59 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"T": lambda: T})  #59 (line in Coconut source)


    return _coconut_tail_call_of(construct)(_coconut_where_go_0(x))  #58 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(push)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def pull(x: T.Any) -> MachineT[Exchange, T.Any]:  #62 (line in Coconut source)
    """
    pull :: Monad m => a' -> Proxy a' a a' a m r
    """  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def _coconut_where_go_1(x: T.Any) -> T.Any:  #66 (line in Coconut source)
        return _coconut_tail_call_of((bind))((bind)(request(x), respond), (lambda y: _coconut_where_go_1(y)))  #67 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_1, None, lambda: {"T": lambda: T})  #67 (line in Coconut source)


    return _coconut_tail_call_of(construct)(_coconut_where_go_1(x))  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pull)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def pushTo(m: _M, func: _coconut.typing.Callable[[T.Any], _M]) -> _M:  #70 (line in Coconut source)
    """
    (>>~) :: Monad m => Proxy a' a b' b m r -> (b -> Proxy b' b c' c m r) -> Proxy a' a c' c m r
    """  #73 (line in Coconut source)
    _coconut_case_match_to_0 = force(m)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #75 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #75 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #75 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #75 (line in Coconut source)
        x = _coconut.unmatched  #75 (line in Coconut source)
        rest = _coconut.unmatched  #75 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #75 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #75 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #75 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #75 (line in Coconut source)
            _coconut_case_match_check_0 = True  #75 (line in Coconut source)
    if _coconut_case_match_check_0:  #75 (line in Coconut source)
        x = _coconut_match_set_name_x  #75 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: pushTo(rest, func)))  #76 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
        if not TYPE_CHECKING:  #77 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await))  #77 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
                _coconut_match_set_name_use = _coconut.unmatched  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #77 (line in Coconut source)
                use = _coconut.unmatched  #77 (line in Coconut source)
                x = _coconut.unmatched  #77 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await))):  #77 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #77 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_0[0]  #77 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0[1]  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Respond):  #77 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Respond and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Respond, 'Respond', 1)  #77 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #77 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_case_match_check_0:  #77 (line in Coconut source)
                use = _coconut_match_set_name_use  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #77 (line in Coconut source)
            return _coconut_tail_call_of(pullFrom)(use, func(x))  #78 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #79 (line in Coconut source)
                _coconut_match_set_name_use = _coconut.unmatched  #79 (line in Coconut source)
                _coconut_match_set_name_asked = _coconut.unmatched  #79 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut.unmatched  #79 (line in Coconut source)
                use = _coconut.unmatched  #79 (line in Coconut source)
                asked = _coconut.unmatched  #79 (line in Coconut source)
                otherwise = _coconut.unmatched  #79 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await))):  #79 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #79 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #79 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_4[0]  #79 (line in Coconut source)
                    _coconut_match_set_name_asked = _coconut_match_temp_4[1]  #79 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_4[2]  #79 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_case_match_check_0:  #79 (line in Coconut source)
                use = _coconut_match_set_name_use  #79 (line in Coconut source)
                asked = _coconut_match_set_name_asked  #79 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #79 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
            return _coconut_tail_call_of(Await)(  #80 (line in Coconut source)
                lambda x: pushTo(use(x), func), asked, Later(lambda: pushTo(otherwise, func)))  #81 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #83 (line in Coconut source)
            action = _coconut.unmatched  #83 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #83 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #83 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_5[0]  #83 (line in Coconut source)
                _coconut_case_match_check_0 = True  #83 (line in Coconut source)
        if _coconut_case_match_check_0:  #83 (line in Coconut source)
            action = _coconut_match_set_name_action  #83 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #83 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(pushTo, {1: func}, 2, ()))  #84 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #85 (line in Coconut source)
        return stopped  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushTo)  #70 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def pullFrom(func: _coconut.typing.Callable[[T.Any], _M], m: _M) -> _M:  #89 (line in Coconut source)
    """
    (+>>) :: Monad m => (b' -> Proxy a' a b' b m r) -> Proxy b' b c' c m r -> Proxy a' a c' c m r
    """  #92 (line in Coconut source)
    _coconut_case_match_to_1 = force(m)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_sentinel  #94 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #94 (line in Coconut source)
    if TYPE_CHECKING:  #94 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #94 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #94 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #94 (line in Coconut source)
        x = _coconut.unmatched  #94 (line in Coconut source)
        rest = _coconut.unmatched  #94 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #94 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #94 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #94 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_7[1]  #94 (line in Coconut source)
            _coconut_case_match_check_1 = True  #94 (line in Coconut source)
    if _coconut_case_match_check_1:  #94 (line in Coconut source)
        x = _coconut_match_set_name_x  #94 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #94 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #94 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: pullFrom(func, rest)))  #95 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #96 (line in Coconut source)
        if not TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_1, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await))  #96 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #96 (line in Coconut source)
                _coconut_match_set_name_use = _coconut.unmatched  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #96 (line in Coconut source)
                use = _coconut.unmatched  #96 (line in Coconut source)
                x = _coconut.unmatched  #96 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await))):  #96 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Await, 'Await', 3)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #96 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_6[0]  #96 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6[1]  #96 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Request):  #96 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Request and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Request, 'Request', 1)  #96 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #96 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #96 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_case_match_check_1:  #96 (line in Coconut source)
                use = _coconut_match_set_name_use  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #96 (line in Coconut source)
            return _coconut_tail_call_of(pushTo)(func(x), use)  #97 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #98 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #98 (line in Coconut source)
                _coconut_match_set_name_use = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_asked = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut.unmatched  #98 (line in Coconut source)
                use = _coconut.unmatched  #98 (line in Coconut source)
                asked = _coconut.unmatched  #98 (line in Coconut source)
                otherwise = _coconut.unmatched  #98 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await))):  #98 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Await, 'Await', 3) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #98 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #98 (line in Coconut source)
                    _coconut_match_set_name_use = _coconut_match_temp_10[0]  #98 (line in Coconut source)
                    _coconut_match_set_name_asked = _coconut_match_temp_10[1]  #98 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_10[2]  #98 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_case_match_check_1:  #98 (line in Coconut source)
                use = _coconut_match_set_name_use  #98 (line in Coconut source)
                asked = _coconut_match_set_name_asked  #98 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #98 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #98 (line in Coconut source)
            return _coconut_tail_call_of(Await)(  #99 (line in Coconut source)
                lambda x: pullFrom(func, use(x)),  #100 (line in Coconut source)
                asked,  #101 (line in Coconut source)
                Later(lambda: pullFrom(func, otherwise)))  #102 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #104 (line in Coconut source)
        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #104 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #104 (line in Coconut source)
            action = _coconut.unmatched  #104 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #104 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #104 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_11[0]  #104 (line in Coconut source)
                _coconut_case_match_check_1 = True  #104 (line in Coconut source)
        if _coconut_case_match_check_1:  #104 (line in Coconut source)
            action = _coconut_match_set_name_action  #104 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #104 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(pullFrom, func))  #105 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #106 (line in Coconut source)
        return stopped  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pullFrom)  #89 (line in Coconut source)


def composePush(f: _coconut.typing.Callable[[T.Any], _M], g: _coconut.typing.Callable[[T.Any], _M]) -> _coconut.typing.Callable[[T.Any], _M]:  #110 (line in Coconut source)
    """
    (>~>) :: Monad m => (_a -> Proxy a' a b' b m r) -> (b -> Proxy b' b c' c m r) -> _a -> Proxy a' a c' c m r
    """  #113 (line in Coconut source)
    return lambda x: pushTo(f(x), g)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composePush)  #110 (line in Coconut source)


def composePull(f: _coconut.typing.Callable[[T.Any], _M], g: _coconut.typing.Callable[[T.Any], _M]) -> _coconut.typing.Callable[[T.Any], _M]:  #117 (line in Coconut source)
    """
    (>+>) :: Monad m => (b' -> Proxy a' a b' b m r) -> (_c' -> Proxy b' b c' c m r) -> _c' -> Proxy a' a c' c m r
    """  #120 (line in Coconut source)
    return lambda x: pullFrom(f, g(x))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composePull)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _closed(m: _M) -> _M:  #124 (line in Coconut source)
    """A machine that has to have everything that it asks for already."""  #125 (line in Coconut source)
    _coconut_case_match_to_2 = m  #126 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #127 (line in Coconut source)
    if TYPE_CHECKING:  #127 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #127 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #127 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #127 (line in Coconut source)
        x = _coconut.unmatched  #127 (line in Coconut source)
        rest = _coconut.unmatched  #127 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Yield if TYPE_CHECKING or _coconut_type(Yield) is _coconut_type else _coconut_checkable(Yield)):  #127 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #127 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_12[0]  #127 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_12[1]  #127 (line in Coconut source)
            _coconut_case_match_check_2 = True  #127 (line in Coconut source)
    if _coconut_case_match_check_2:  #127 (line in Coconut source)
        x = _coconut_match_set_name_x  #127 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #127 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #127 (line in Coconut source)
        return _coconut_tail_call_of(Yield)(x, Later(lambda: _closed(rest)))  #128 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #129 (line in Coconut source)
            _coconut_match_set_name_get = _coconut.unmatched  #129 (line in Coconut source)
            get = _coconut.unmatched  #129 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Later if TYPE_CHECKING or _coconut_type(Later) is _coconut_type else _coconut_checkable(Later)):  #129 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Later, 'Later', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #129 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_13[0]  #129 (line in Coconut source)
                _coconut_case_match_check_2 = True  #129 (line in Coconut source)
        if _coconut_case_match_check_2:  #129 (line in Coconut source)
            get = _coconut_match_set_name_get  #129 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #129 (line in Coconut source)
            return _coconut_tail_call_of(Later)(lambda: _closed(get()))  #130 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #131 (line in Coconut source)
        if TYPE_CHECKING:  #131 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #131 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #131 (line in Coconut source)
            action = _coconut.unmatched  #131 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Acting if TYPE_CHECKING or _coconut_type(Acting) is _coconut_type else _coconut_checkable(Acting)):  #131 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #131 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_14[0]  #131 (line in Coconut source)
                _coconut_case_match_check_2 = True  #131 (line in Coconut source)
        if _coconut_case_match_check_2:  #131 (line in Coconut source)
            action = _coconut_match_set_name_action  #131 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #131 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _closed)  #132 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #133 (line in Coconut source)
            _coconut_match_set_name_asked = _coconut.unmatched  #133 (line in Coconut source)
            asked = _coconut.unmatched  #133 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Await if TYPE_CHECKING or _coconut_type(Await) is _coconut_type else _coconut_checkable(Await)):  #133 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, Await, 'Await', 3)  # type: _coconut_matched_fields  #133 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #133 (line in Coconut source)
                _coconut_match_set_name_asked = _coconut_match_temp_15[1]  #133 (line in Coconut source)
                _coconut_case_match_check_2 = True  #133 (line in Coconut source)
        if _coconut_case_match_check_2:  #133 (line in Coconut source)
            asked = _coconut_match_set_name_asked  #133 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #133 (line in Coconut source)
            raise TypeError(f"runEffect: nothing is there to answer {asked!r}")  #134 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #135 (line in Coconut source)
        return stopped  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #124 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def runEffect(m: MachineT[Exchange, T.Any]) -> T.Any:  #139 (line in Coconut source)
    """
    runEffect :: Monad m => Effect m o -> m [o]
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(runT)(_closed(m))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEffect)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def runEffect_(m: MachineT[Exchange, T.Any]) -> T.Any:  #146 (line in Coconut source)
    """
    runEffect_ :: Monad m => Effect m o -> m ()
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(runT_)(_closed(m))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEffect_)  #146 (line in Coconut source)


__all__ = [  #153 (line in Coconut source)
    "Exchange",  #154 (line in Coconut source)
    "request",  #155 (line in Coconut source)
    "respond",  #156 (line in Coconut source)
    "push",  #157 (line in Coconut source)
    "pull",  #158 (line in Coconut source)
    "pushTo",  #159 (line in Coconut source)
    "pullFrom",  #160 (line in Coconut source)
    "composePush",  #161 (line in Coconut source)
    "composePull",  #162 (line in Coconut source)
    "runEffect",  #163 (line in Coconut source)
    "runEffect_",  #164 (line in Coconut source)
    "Proxy",  #165 (line in Coconut source)
    "Request",  #166 (line in Coconut source)
    "Respond"]  #167 (line in Coconut source)
