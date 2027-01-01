#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5d7d5543

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Data/Validity.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Validity: what makes a value of a type valid, as a method of the type, and
what exactly is wrong with one that isn't (the validity package):
    data Shift(start: int, end: int):
        def __validity__(self) -> Validation = mconcat([
            genericValidate(self),
            declare("The start is before the end", self.start < self.end),
        ])
    prettyValidate(Shift(9, 5)) == Left(
        "Violated: The start is before the end"
    )
What's in a list, a tuple, a Maybe, a mapping, or the fields of another data
type is looked at too. Data.GenValidity makes random valid values.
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #17 (line in Coconut source)
from collections.abc import Set as _Set  #17 (line in Coconut source)
from math import isinf  #18 (line in Coconut source)
from math import isnan  #18 (line in Coconut source)

from prelude.base.deriving import deriving  #20 (line in Coconut source)
from prelude.base.deriving import Ord  #20 (line in Coconut source)
from prelude.base.deriving import Read  #20 (line in Coconut source)
from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.show import show  #23 (line in Coconut source)


@deriving(Ord, Read)  #26 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ValidationChain'))  #27 (line in Coconut source)
class _coconut_union_ValidationChain(_coconut.union_base):  #27 (line in Coconut source)
    """
    data ValidationChain = Violated String | Location String ValidationChain
    -- something that's wrong, in the places that it's in
    """  #31 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Violated], _coconut.typing.Type[Location]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ValidationChain]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('Violated', 'Location')  #27 (line in Coconut source)
class Violated(_coconut_union_ValidationChain, _coconut.NamedTuple("Violated", [("message", 'str')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('message',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        message: str  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #32 (line in Coconut source)
class Location(_coconut_union_ValidationChain, _coconut.NamedTuple("Location", [("place", 'str'), ("chain", 'ValidationChain')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('place', 'chain')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        place: str  #33 (line in Coconut source)
        chain: ValidationChain  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (place, chain,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('place', 'chain'))  #33 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    ValidationChain: _coconut.typing.TypeAlias = Violated | Location  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union_ValidationChain.__union_variants__ = (Violated, Location)  #27 (line in Coconut source)
    _coconut_union_ValidationChain.__union__ = _coconut_union_ValidationChain  #27 (line in Coconut source)
    ValidationChain = _coconut_union_ValidationChain  #27 (line in Coconut source)

@deriving(Ord, Read)  #36 (line in Coconut source)
class Validation(_coconut.NamedTuple("Validation", [("unValidation", '_coconut.typing.Sequence[ValidationChain]')])):  #37 (line in Coconut source)
    """
    newtype Validation = Validation { unValidation :: [ValidationChain] }
    -- everything that's wrong with something
    """  #41 (line in Coconut source)

    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('unValidation',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        unValidation: _coconut.typing.Sequence[ValidationChain]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unValidation,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    @_coconut_tco  #43 (line in Coconut source)
    def __mappend__(self, other: Validation) -> Validation:  #43 (line in Coconut source)
        return _coconut_tail_call_of(Validation)([*self.unValidation, *other.unValidation])  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def __mempty__() -> Validation:  #47 (line in Coconut source)
        return _coconut_tail_call_of(Validation)([])  #47 (line in Coconut source)


    #: valid :: Validation

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unValidation',))  #47 (line in Coconut source)

valid: Validation = Validation([])  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def validate(x: T.Any) -> Validation:  #54 (line in Coconut source)
        """
    validate :: Validity a => a -> Validation
    -- by __validity__(self), or else that of everything in x
    """  #54 (line in Coconut source)

        _coconut_case_x_0 = x  #60 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__validity__"):  #60 (line in Coconut source)
            return method(_coconut_case_x_0, "__validity__")()  #60 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #61 (line in Coconut source)
        return genericValidate(_coconut_case_x_1)  #61 (line in Coconut source)


else:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Validation'})  #54 (line in Coconut source)
    def validate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """
    validate :: Validity a => a -> Validation
    -- by __validity__(self), or else that of everything in x
    """  #54 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #60 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                x = _coconut_match_set_name_x  #60 (line in Coconut source)
                if (defines)(x, "__validity__"):  #60 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__validity__"))()  #60 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut_match_check_0 = False  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #61 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)

                return _coconut_tail_call_of(genericValidate)(x)  #61 (line in Coconut source)



        if _coconut_match_check_0 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def validate', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def genericValidate(x: T.Any) -> Validation:  #64 (line in Coconut source)
        """
    genericValidate :: (Generic a, GValidity (Rep a)) => a -> Validation
    -- validate for x's own parts, for a __validity__ to begin with
    """  #64 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Just, _coconut.typing.cast(Just, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #70 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #70 (line in Coconut source)
            _coconut_case_x_2 = x  #70 (line in Coconut source)
            return delve("The 'Just'", _coconut_case_x_2.x)  #70 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Left, _coconut.typing.cast(Left, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #71 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #71 (line in Coconut source)
            _coconut_case_x_3 = x  #71 (line in Coconut source)
            return delve("The 'Left'", _coconut_case_x_3.x)  #71 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Right, _coconut.typing.cast(Right, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #72 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #72 (line in Coconut source)
            _coconut_case_x_4 = x  #72 (line in Coconut source)
            return delve("The 'Right'", _coconut_case_x_4.x)  #72 (line in Coconut source)
        _coconut_case_item_0 = x  #73 (line in Coconut source)
        if _coconut.bool():  #73 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, tuple)  #73 (line in Coconut source)
            _coconut_case_x_5 = _coconut_case_item_0  #73 (line in Coconut source)
            if (hasattr)(_coconut_case_x_5, "_fields"):  #73 (line in Coconut source)
                return decorate(type(_coconut_case_x_5).__name__, _all(  #74 (line in Coconut source)
                    map(delve, T.cast(T.Any, _coconut_case_x_5)._fields, tuple.__iter__(_coconut_case_x_5))))  #75 (line in Coconut source)
        _coconut_case_item_1 = x  #77 (line in Coconut source)
        if _coconut.bool():  #77 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, tuple)  #77 (line in Coconut source)
            if len(_coconut_case_x_6) in _tuples:  #77 (line in Coconut source)
                return _all(  #78 (line in Coconut source)
                    (delve(f"The {nth} element of the {_tuples[len(_coconut_case_x_6)]}", y)  #79 (line in Coconut source)
                    for nth, y in zip(_ordinals, _coconut_case_x_6)))  #80 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #82 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #82 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #82 (line in Coconut source)
            return _all(  #83 (line in Coconut source)
                (delve("The key " + show(k), k).__mappend__(  #84 (line in Coconut source)
                    delve("The value of " + show(k), y))  #85 (line in Coconut source)
                for k, y in _coconut_case_x_7.items()))  #87 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #89 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #89 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #89 (line in Coconut source)
            return _all((delve("The element " + show(y), y) for y in _coconut_case_x_8))  #89 (line in Coconut source)
        _coconut_case_item_2 = x  #90 (line in Coconut source)
        if _coconut.bool():  #90 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #90 (line in Coconut source)
            return decorateList(_coconut_case_x_9, validate)  #90 (line in Coconut source)
        return valid  #91 (line in Coconut source)


else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Validation'})  #64 (line in Coconut source)
    def genericValidate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """
    genericValidate :: (Generic a, GValidity (Rep a)) => a -> Validation
    -- validate for x's own parts, for a __validity__ to begin with
    """  #64 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
        if not _coconut_match_check_1:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, Just):  #70 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #70 (line in Coconut source)
                    if not _coconut_match_kwargs:  #70 (line in Coconut source)
                        _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                x = _coconut_match_set_name_x  #70 (line in Coconut source)

                return _coconut_tail_call_of(delve)("The 'Just'", x.x)  #70 (line in Coconut source)

        if not _coconut_match_check_1:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, Left):  #71 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_1 = True  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                x = _coconut_match_set_name_x  #71 (line in Coconut source)

                return _coconut_tail_call_of(delve)("The 'Left'", x.x)  #71 (line in Coconut source)

        if not _coconut_match_check_1:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, Right):  #72 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_1 = True  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)

                return _coconut_tail_call_of(delve)("The 'Right'", x.x)  #72 (line in Coconut source)

        if not _coconut_match_check_1:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #73 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_5, tuple):  #73 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_1 = True  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)
                x = _coconut_match_set_name_x  #73 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #73 (line in Coconut source)

                    return _coconut_tail_call_of(decorate)(type(x).__name__, _all(  #74 (line in Coconut source)
                        map(delve, T.cast(T.Any, x)._fields, tuple.__iter__(x))))  #75 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    _coconut_match_check_1 = False  #73 (line in Coconut source)

        if not _coconut_match_check_1:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_6, tuple):  #77 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)
                if len(x) in _tuples:  #77 (line in Coconut source)

                    return _coconut_tail_call_of(_all)(  #78 (line in Coconut source)
                        (delve(f"The {nth} element of the {_tuples[len(x)]}", y)  #79 (line in Coconut source)
                        for nth, y in zip(_ordinals, x)))  #80 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut_match_check_1 = False  #77 (line in Coconut source)

        if not _coconut_match_check_1:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #82 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, _Mapping):  #82 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_1 = True  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)

                return _coconut_tail_call_of(_all)(  #83 (line in Coconut source)
                    (delve("The key " + show(k), k).__mappend__(  #84 (line in Coconut source)
                        delve("The value of " + show(k), y))  #85 (line in Coconut source)
                    for k, y in x.items()))  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #89 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, _Set):  #89 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                x = _coconut_match_set_name_x  #89 (line in Coconut source)

                return _coconut_tail_call_of(_all)((delve("The element " + show(y), y) for y in x))  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #90 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_9, (list, tuple)):  #90 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)

                return _coconut_tail_call_of(decorateList)(x, validate)  #90 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)

                return valid  #91 (line in Coconut source)



        if _coconut_match_check_1 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def genericValidate', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




_ordinals = ("first", "second", "third", "fourth", "fifth", "sixth")  #94 (line in Coconut source)

_tuples = {2: "tuple", 3: "triple", 4: "quadruple", 5: "quintuple", 6: "sextuple"}  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _all(xs: _coconut.typing.Iterable[Validation]) -> Validation:  #99 (line in Coconut source)
    return _coconut_tail_call_of(Validation)(list(flatten((x.unValidation for x in xs))))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all)  #99 (line in Coconut source)


def trivialValidation(_x: T.Any) -> Validation:  #103 (line in Coconut source)
    """trivialValidation :: a -> Validation"""  #104 (line in Coconut source)
    return valid  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trivialValidation)  #103 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def check(ok: bool, message: str) -> Validation:  #108 (line in Coconut source)
    """check :: Bool -> String -> Validation"""  #109 (line in Coconut source)
    if ok:  #110 (line in Coconut source)
        return valid  #110 (line in Coconut source)
    return _coconut_tail_call_of(Validation)([Violated(message),])  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #108 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def declare(message: str, ok: bool) -> Validation:  #113 (line in Coconut source)
    """
    declare :: String -> Bool -> Validation
    -- what should be so, and whether it is
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(check)(ok, message)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(declare)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def invalid(message: str) -> Validation:  #121 (line in Coconut source)
    """invalid :: String -> Validation"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(check)(False, message)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invalid)  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def annotate(x: T.Any, place: str) -> Validation:  #126 (line in Coconut source)
    """annotate :: Validity a => a -> String -> Validation"""  #127 (line in Coconut source)
    return _coconut_tail_call_of(decorate)(place, validate(x))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #126 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def delve(place: str, x: T.Any) -> Validation:  #131 (line in Coconut source)
    """
    delve :: Validity a => String -> a -> Validation
    -- everything that's wrong with x, which is at a place with this name
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(decorate)(place, validate(x))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delve)  #131 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def decorate(place: str, validation: Validation) -> Validation:  #139 (line in Coconut source)
    """decorate :: String -> Validation -> Validation"""  #140 (line in Coconut source)
    return _coconut_tail_call_of(Validation)(list(_coconut.map(_coconut_partial(Location, place), validation.unValidation)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorate)  #139 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def decorateList(xs: _coconut.typing.Iterable[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Validation]) -> Validation:  #144 (line in Coconut source)
    """decorateList :: [a] -> (a -> Validation) -> Validation"""  #145 (line in Coconut source)
    return _coconut_tail_call_of(_all)(  #146 (line in Coconut source)
        (decorate(f"The element at index {i} in the list", func(x))  #147 (line in Coconut source)
        for i, x in enumerate(xs)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorateList)  #144 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def decorateString(s: str, func: _coconut.typing.Callable[[str], Validation]) -> Validation:  #152 (line in Coconut source)
    """decorateString :: String -> (Char -> Validation) -> Validation"""  #153 (line in Coconut source)
    return _coconut_tail_call_of(decorateList)(s, func)  #154 (line in Coconut source)


# Checks for some types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorateString)  #152 (line in Coconut source)


def isUtf16SurrogateCodePoint(c: str) -> bool:  #160 (line in Coconut source)
    """isUtf16SurrogateCodePoint :: Char -> Bool"""  #161 (line in Coconut source)
    return "\ud800" <= c <= "\udfff"  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isUtf16SurrogateCodePoint)  #160 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def validateCharNotUtf16SurrogateCodePoint(c: str) -> Validation:  #165 (line in Coconut source)
    """validateCharNotUtf16SurrogateCodePoint :: Char -> Validation"""  #166 (line in Coconut source)
    return _coconut_tail_call_of(declare)(  #167 (line in Coconut source)
        "The character is not a UTF16 surrogate codepoint",  #168 (line in Coconut source)
        not isUtf16SurrogateCodePoint(c))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateCharNotUtf16SurrogateCodePoint)  #165 (line in Coconut source)


def isLineSeparator(c: str) -> bool:  #173 (line in Coconut source)
    """isLineSeparator :: Char -> Bool"""  #174 (line in Coconut source)
    return c in ("\n", "\r")  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLineSeparator)  #173 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def validateCharNotLineSeparator(c: str) -> Validation:  #178 (line in Coconut source)
    """validateCharNotLineSeparator :: Char -> Validation"""  #179 (line in Coconut source)
    return _coconut_tail_call_of(declare)("The character is not a line separator", not isLineSeparator(c))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateCharNotLineSeparator)  #178 (line in Coconut source)


def isSingleLine(s: str) -> bool:  #183 (line in Coconut source)
    """isSingleLine :: String -> Bool"""  #184 (line in Coconut source)
    return not any(map(isLineSeparator, s))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSingleLine)  #183 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def validateStringSingleLine(s: str) -> Validation:  #188 (line in Coconut source)
    """validateStringSingleLine :: String -> Validation"""  #189 (line in Coconut source)
    return _coconut_tail_call_of(decorateString)(s, validateCharNotLineSeparator)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateStringSingleLine)  #188 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def validateNotNaN(x: float) -> Validation:  #193 (line in Coconut source)
    """validateNotNaN :: RealFloat a => a -> Validation"""  #194 (line in Coconut source)
    return _coconut_tail_call_of(declare)("The RealFloat is not NaN.", not isnan(x))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateNotNaN)  #193 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def validateNotInfinite(x: float) -> Validation:  #198 (line in Coconut source)
    """validateNotInfinite :: RealFloat a => a -> Validation"""  #199 (line in Coconut source)
    return _coconut_tail_call_of(declare)("The RealFloat is not infinite.", not isinf(x))  #200 (line in Coconut source)


# Results:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateNotInfinite)  #198 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def isValid(x: T.Any) -> bool:  #206 (line in Coconut source)
    """isValid :: Validity a => a -> Bool"""  #207 (line in Coconut source)
    return _coconut_tail_call_of(validationIsValid)(validate(x))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValid)  #206 (line in Coconut source)


def isInvalid(x: T.Any) -> bool:  #211 (line in Coconut source)
    """isInvalid :: Validity a => a -> Bool"""  #212 (line in Coconut source)
    return not isValid(x)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInvalid)  #211 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def constructValid(x: _coconut_typevar_A_1) -> Maybe[_coconut_typevar_A_1]:  #216 (line in Coconut source)
    """constructValid :: Validity a => a -> Maybe a"""  #217 (line in Coconut source)
    if isValid(x):  #218 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #218 (line in Coconut source)
    return nothing  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructValid)  #216 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def constructValidUnsafe(x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #221 (line in Coconut source)
    """
    constructValidUnsafe :: (Show a, Validity a) => a -> a
    -- x, or an error if it isn't valid
    """  #225 (line in Coconut source)
    if isValid(x):  #226 (line in Coconut source)
        return x  #226 (line in Coconut source)
    return _coconut_tail_call_of(error)(show(x) + " is not valid")  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructValidUnsafe)  #221 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def checkValidity(x: _coconut_typevar_A_3) -> Either[_coconut.typing.Sequence[ValidationChain], _coconut_typevar_A_3]:  #229 (line in Coconut source)
    """checkValidity :: Validity a => a -> Either [ValidationChain] a"""  #230 (line in Coconut source)
    _coconut_where_wrong_0 = validate(x).unValidation  #232 (line in Coconut source)


    if _coconut_where_wrong_0:  #231 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_wrong_0)  #231 (line in Coconut source)
    return _coconut_tail_call_of(Right)(x)  #231 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkValidity)  #229 (line in Coconut source)


def validationIsValid(validation: Validation) -> bool:  #235 (line in Coconut source)
    """validationIsValid :: Validation -> Bool"""  #236 (line in Coconut source)
    return not validation.unValidation  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validationIsValid)  #235 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #240 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def prettyValidate(x: _coconut_typevar_A_4) -> Either[str, _coconut_typevar_A_4]:  #240 (line in Coconut source)
    """
    prettyValidate :: Validity a => a -> Either String a
    -- x, or what's wrong with it, for someone to read
    """  #244 (line in Coconut source)
    _coconut_case_match_to_0 = prettyValidation(validate(x))  #245 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #246 (line in Coconut source)
    if TYPE_CHECKING:  #246 (line in Coconut source)
        _coconut_match_set_name_message = _coconut.unmatched  #246 (line in Coconut source)
        message = _coconut.unmatched  #246 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #246 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #246 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_10[0]  #246 (line in Coconut source)
            _coconut_case_match_check_0 = True  #246 (line in Coconut source)
    if _coconut_case_match_check_0:  #246 (line in Coconut source)
        message = _coconut_match_set_name_message  #246 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #246 (line in Coconut source)
        return _coconut_tail_call_of(Left)(message)  #247 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #248 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyValidate)  #240 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def prettyValidation(validation: Validation) -> Maybe[str]:  #252 (line in Coconut source)
    """
    prettyValidation :: Validation -> Maybe String
    -- a line for each place, further in than the one that it's in
    """  #256 (line in Coconut source)
    if validation.unValidation:  #259 (line in Coconut source)
        return _coconut_tail_call_of(Just)("\n".join(map(_pretty_chain, validation.unValidation)))  #258 (line in Coconut source)
    return nothing  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyValidation)  #252 (line in Coconut source)


if TYPE_CHECKING:  #264 (line in Coconut source)
    def _chain_lines(chain: ValidationChain) -> T.Tuple[str, ...]:  #264 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #264 (line in Coconut source)
            if _coconut.isinstance(chain, Violated) or _coconut.isinstance(chain, Location):  #264 (line in Coconut source)
                pass  #264 (line in Coconut source)
            else:  #264 (line in Coconut source)
                _coconut.match_must_be_total(chain)  #264 (line in Coconut source)
        if _coconut.isinstance(chain, Violated):  #266 (line in Coconut source)
            message = chain.message  #266 (line in Coconut source)
            return ("Violated: " + message,)  #266 (line in Coconut source)
        if _coconut.isinstance(chain, Location):  #267 (line in Coconut source)
            place = chain.place  #267 (line in Coconut source)
            _coconut_case_chain_0 = chain.chain  #267 (line in Coconut source)
            return (place, *_chain_lines(_coconut_case_chain_0))  #267 (line in Coconut source)


        raise _coconut.NotImplementedError  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    @_coconut_match_params('1 chain', {"chain": 'ValidationChain', "return": 'T.Tuple[str, ...]'})  #264 (line in Coconut source)
    def _chain_lines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
        if not _coconut_match_check_2:  #266 (line in Coconut source)
            if _coconut_match_args_len == 1:  #266 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Violated):  #266 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_11, Violated, 'Violated', 1)  #266 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_12[0]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_2 = True  #266 (line in Coconut source)
            if _coconut_match_check_2:  #266 (line in Coconut source)
                message = _coconut_match_set_name_message  #266 (line in Coconut source)

                return ("Violated: " + message,)  #266 (line in Coconut source)

        if not _coconut_match_check_2:  #267 (line in Coconut source)
            if _coconut_match_args_len == 1:  #267 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Location):  #267 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_13, Location, 'Location', 2)  #267 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #267 (line in Coconut source)
                        _coconut_match_set_name_place = _coconut_match_temp_14[0]  #267 (line in Coconut source)
                        _coconut_match_set_name_chain = _coconut_match_temp_14[1]  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_2 = True  #267 (line in Coconut source)
            if _coconut_match_check_2:  #267 (line in Coconut source)
                place = _coconut_match_set_name_place  #267 (line in Coconut source)
                chain = _coconut_match_set_name_chain  #267 (line in Coconut source)

                return (place, *_chain_lines(chain))  #267 (line in Coconut source)



        if _coconut_match_check_2 is False:  #264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _chain_lines', _coconut_match_args, _coconut_match_kwargs)  #264 (line in Coconut source)




def _pretty_chain(chain: ValidationChain) -> str:  #270 (line in Coconut source)
    return "\n".join(  #270 (line in Coconut source)
        [" " * i + "\\ " + line if i else line for i, line in enumerate(_chain_lines(chain))])  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pretty_chain)  #270 (line in Coconut source)


__all__ = [  #275 (line in Coconut source)
    "ValidationChain",  #276 (line in Coconut source)
    "Violated",  #277 (line in Coconut source)
    "Location",  #278 (line in Coconut source)
    "Validation",  #279 (line in Coconut source)
    "valid",  #280 (line in Coconut source)
    "validate",  #281 (line in Coconut source)
    "genericValidate",  #282 (line in Coconut source)
    "trivialValidation",  #283 (line in Coconut source)
    "check",  #284 (line in Coconut source)
    "declare",  #285 (line in Coconut source)
    "invalid",  #286 (line in Coconut source)
    "annotate",  #287 (line in Coconut source)
    "delve",  #288 (line in Coconut source)
    "decorate",  #289 (line in Coconut source)
    "decorateList",  #290 (line in Coconut source)
    "decorateString",  #291 (line in Coconut source)
    "isUtf16SurrogateCodePoint",  #292 (line in Coconut source)
    "validateCharNotUtf16SurrogateCodePoint",  #293 (line in Coconut source)
    "isLineSeparator",  #294 (line in Coconut source)
    "validateCharNotLineSeparator",  #295 (line in Coconut source)
    "isSingleLine",  #296 (line in Coconut source)
    "validateStringSingleLine",  #297 (line in Coconut source)
    "validateNotNaN",  #298 (line in Coconut source)
    "validateNotInfinite",  #299 (line in Coconut source)
    "isValid",  #300 (line in Coconut source)
    "isInvalid",  #301 (line in Coconut source)
    "constructValid",  #302 (line in Coconut source)
    "constructValidUnsafe",  #303 (line in Coconut source)
    "checkValidity",  #304 (line in Coconut source)
    "validationIsValid",  #305 (line in Coconut source)
    "prettyValidate",  #306 (line in Coconut source)
    "prettyValidation"]  #307 (line in Coconut source)
