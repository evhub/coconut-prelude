#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd35510dc

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Server/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Server.Types: what types need to say, for an API that's made
from them, and values that stand for what Haskell says with types.

The name of a directive and whatever else belongs to a type is put on it by
@directives, a decorator.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

from prelude.base.classes import Mempty  #11 (line in Coconut source)
from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
import prelude.Data.Aeson as _A  #13 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DirectiveLocation  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import ScalarValue  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Value  #14 (line in Coconut source)


# Types for fields:


class ID(_coconut.NamedTuple("ID", [("unpackID", 'str')])):  #20 (line in Coconut source)
    """
    newtype ID = ID {unpackID :: Text}
    -- what identifies something, which can also be given as a number
    """  #24 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('unpackID',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        unpackID: str  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unpackID,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    __record_syntax__ = True  #25 (line in Coconut source)

    def __str__(self) -> str:  #27 (line in Coconut source)
        return self.unpackID  #27 (line in Coconut source)


    def __encodeScalar__(self) -> ScalarValue:  #29 (line in Coconut source)
        return self.unpackID  #29 (line in Coconut source)


    if TYPE_CHECKING:  #31 (line in Coconut source)
        @staticmethod  #31 (line in Coconut source)
        @_coconut_tco  #31 (line in Coconut source)
        def __decodeScalar__(x: ScalarValue) -> Either[str, ID]:  #31 (line in Coconut source)

            if (_coconut.isinstance)(x, str):  #34 (line in Coconut source)
                text = x  #34 (line in Coconut source)
                return Right(ID(text))  #34 (line in Coconut source)
            if (_coconut.isinstance)(x, int) and not (_coconut.isinstance)(x, bool):  #35 (line in Coconut source)
                n = x  #35 (line in Coconut source)
                return Right(ID(str(n)))  #35 (line in Coconut source)
            return Left("ID can only be String or number")  #36 (line in Coconut source)

    else:  #31 (line in Coconut source)
        @staticmethod  #31 (line in Coconut source)
        @_coconut_tco  #32 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'ScalarValue', "return": 'Either[str, ID]'}, classdict=_coconut.locals())  #32 (line in Coconut source)
        def __decodeScalar__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #32 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #32 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
            if not _coconut_match_check_0:  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #34 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_0  #34 (line in Coconut source)
                    if not _coconut_match_kwargs:  #34 (line in Coconut source)
                        _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    text = _coconut_match_set_name_text  #34 (line in Coconut source)
                    if (_coconut.isinstance)(text, str):  #34 (line in Coconut source)

                        return _coconut_tail_call_of(Right)(ID(text))  #34 (line in Coconut source)
                    else:  #34 (line in Coconut source)
                        _coconut_match_check_0 = False  #34 (line in Coconut source)

            if not _coconut_match_check_0:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #35 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1  #35 (line in Coconut source)
                    if not _coconut_match_kwargs:  #35 (line in Coconut source)
                        _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    n = _coconut_match_set_name_n  #35 (line in Coconut source)
                    if (_coconut.isinstance)(n, int) and not (_coconut.isinstance)(n, bool):  #35 (line in Coconut source)

                        return _coconut_tail_call_of(Right)(ID(str(n)))  #35 (line in Coconut source)
                    else:  #35 (line in Coconut source)
                        _coconut_match_check_0 = False  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("ID can only be String or number")  #36 (line in Coconut source)


            if _coconut_match_check_0 is False:  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __decodeScalar__', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




    @_coconut_tco  #38 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #38 (line in Coconut source)
        return _coconut_tail_call_of(_A.String)(self.unpackID)  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def __parseJSON__(v: _A.Value, *_: T.Any) -> Either[str, ID]:  #41 (line in Coconut source)
        _coconut_case_match_to_0 = v  #42 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #43 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #43 (line in Coconut source)
            text = _coconut.unmatched  #43 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_0, _A.String):  #43 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #43 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #43 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_2[0]  #43 (line in Coconut source)
                _coconut_case_match_check_0 = True  #43 (line in Coconut source)
        if _coconut_case_match_check_0:  #43 (line in Coconut source)
            text = _coconut_match_set_name_text  #43 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
            return _coconut_tail_call_of(Right)(ID(text))  #43 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #44 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #44 (line in Coconut source)
                n = _coconut.unmatched  #44 (line in Coconut source)
            if _coconut_isinstance(_coconut_case_match_to_0, _A.Number):  #44 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, _A.Number, '_A.Number', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #44 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3[0]  #44 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_case_match_check_0:  #44 (line in Coconut source)
                n = _coconut_match_set_name_n  #44 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #44 (line in Coconut source)
                return _coconut_tail_call_of(Right)(ID(str(n)))  #44 (line in Coconut source)
        return _coconut_tail_call_of(Left)("input must be scalar value")  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unpackID',))  #45 (line in Coconut source)

_coconut_typevar_Name_0 = _coconut.typing.TypeVar("_coconut_typevar_Name_0", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    class _coconut_data_fields_Arg(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Name_0, _coconut_typevar_A_0]):  #48 (line in Coconut source)
        __match_args__ = ('argValue',)  #48 (line in Coconut source)
        def __new__(cls, argValue: '_coconut_typevar_A_0') -> 'Arg[_coconut.typing.Any, _coconut_typevar_A_0]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def argValue(self) -> '_coconut_typevar_A_0':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    class _coconut_data_fields_Arg(_coconut.NamedTuple("Arg", [("argValue", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_Name_0, _coconut_typevar_A_0]):  #48 (line in Coconut source)
        __slots__ = ()  #48 (line in Coconut source)
class Arg(_coconut_data_fields_Arg[_coconut_typevar_Name_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_Name_0, _coconut_typevar_A_0]):  #48 (line in Coconut source)
    """
    newtype Arg (name :: Symbol) a = Arg {argValue :: a}
    -- one argument and its name: Arg[T.Literal["id"], ID] -> … is the type
    --  of a field with an argument id
    """  #53 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('argValue',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        argValue: _coconut_typevar_A_0  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (argValue,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    __record_syntax__ = True  #54 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('argValue',))  #54 (line in Coconut source)

_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #57 (line in Coconut source)
class _coconut_union_TypeGuard(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_U_0]):  #57 (line in Coconut source)
    """
    data TypeGuard interface union = ResolveInterface interface | ResolveType union
    -- one of the types of a union (or just one type), which all implement
    --  the interface that the field has
    """  #62 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_TypeGuard[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #57 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TypeGuard[_coconut.typing.Any, _coconut.typing.Any]]]'  #57 (line in Coconut source)
    else:  #57 (line in Coconut source)
        _coconut_union_variants = ('ResolveInterface', 'ResolveType')  #57 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TypeGuard = _coconut.class_named(_coconut_py_str('TypeGuard'))(_coconut_union_TypeGuard)  #57 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    class _coconut_data_fields_ResolveInterface(_coconut.typing.Tuple['_coconut_typevar_I_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_U_0]):  #63 (line in Coconut source)
        __match_args__ = ('interface',)  #63 (line in Coconut source)
        def __new__(cls, interface: '_coconut_typevar_I_0') -> 'ResolveInterface[_coconut_typevar_I_0, _coconut.typing.Any]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def interface(self) -> '_coconut_typevar_I_0':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    class _coconut_data_fields_ResolveInterface(_coconut.NamedTuple("ResolveInterface", [("interface", '_coconut_typevar_I_0')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_U_0]):  #63 (line in Coconut source)
        __slots__ = ()  #63 (line in Coconut source)
class ResolveInterface(_coconut_union_TypeGuard[_coconut_typevar_I_0, _coconut_typevar_U_0], _coconut_data_fields_ResolveInterface[_coconut_typevar_I_0, _coconut_typevar_U_0], _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('interface',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        interface: _coconut_typevar_I_0  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interface,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interface',))  #63 (line in Coconut source)
if TYPE_CHECKING:  #64 (line in Coconut source)
    class _coconut_data_fields_ResolveType(_coconut.typing.Tuple['_coconut_typevar_U_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_U_0]):  #64 (line in Coconut source)
        __match_args__ = ('union_',)  #64 (line in Coconut source)
        def __new__(cls, union_: '_coconut_typevar_U_0') -> 'ResolveType[_coconut.typing.Any, _coconut_typevar_U_0]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def union_(self) -> '_coconut_typevar_U_0':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    class _coconut_data_fields_ResolveType(_coconut.NamedTuple("ResolveType", [("union_", '_coconut_typevar_U_0')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_U_0]):  #64 (line in Coconut source)
        __slots__ = ()  #64 (line in Coconut source)
class ResolveType(_coconut_union_TypeGuard[_coconut_typevar_I_0, _coconut_typevar_U_0], _coconut_data_fields_ResolveType[_coconut_typevar_I_0, _coconut_typevar_U_0], _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('union_',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        union_: _coconut_typevar_U_0  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (union_,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('union_',))  #64 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    TypeGuard: _coconut.typing.TypeAlias = _coconut.typing.Union[ResolveInterface[_coconut_typevar_I_0, _coconut_typevar_U_0], ResolveType[_coconut_typevar_I_0, _coconut_typevar_U_0]]  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    _coconut_union_TypeGuard.__union_variants__ = (ResolveInterface, ResolveType)  #57 (line in Coconut source)
    _coconut_union_TypeGuard.__union__ = _coconut_union_TypeGuard  #57 (line in Coconut source)
    TypeGuard = _coconut_union_TypeGuard  #57 (line in Coconut source)

class Undefined(_coconut.collections.namedtuple("Undefined", ())):  #67 (line in Coconut source)
    """
    newtype Undefined m = Undefined Bool
    -- instead of an operation that an API doesn't have
    """  #71 (line in Coconut source)


    # Directives:


    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ()  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)

class GQLDirective():  #77 (line in Coconut source)
    """
    class GQLDirective a where
      type DIRECTIVE_LOCATIONS a :: [DirectiveLocation]
      excludeFromSchema :: f a -> Bool

    The base class of types of directives, whose __locations__ are where they
    can be, and whose methods, the VisitType, VisitField, and VisitEnum
    classes, can change what they're used for. A directive is an argument of
    @directives, or of typeDirective, fieldDirective, or enumDirective.
    """  #87 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    __locations__: T.ClassVar[_coconut.typing.Sequence[DirectiveLocation]] = ()  #89 (line in Coconut source)
    __excludeFromSchema__: T.ClassVar[bool] = False  #90 (line in Coconut source)

    def __visitTypeName__(self, isInput: bool, name: str) -> str:  #92 (line in Coconut source)
        return name  #92 (line in Coconut source)


    def __visitTypeDescription__(  #94 (line in Coconut source)
        self,  #95 (line in Coconut source)
        description: Maybe[str]  #96 (line in Coconut source)
        ) -> Maybe[str]:  #97 (line in Coconut source)
        return description  #97 (line in Coconut source)


    def __visitFieldNames__(self, name: str) -> str:  #99 (line in Coconut source)
        return name  #99 (line in Coconut source)


    def __visitEnumNames__(self, name: str) -> str:  #101 (line in Coconut source)
        return name  #101 (line in Coconut source)


    def __visitFieldName__(self, name: str) -> str:  #103 (line in Coconut source)
        return name  #103 (line in Coconut source)


    def __visitFieldDescription__(  #105 (line in Coconut source)
        self,  #106 (line in Coconut source)
        description: Maybe[str]  #107 (line in Coconut source)
        ) -> Maybe[str]:  #108 (line in Coconut source)
        return description  #108 (line in Coconut source)


    def __visitFieldDefaultValue__(self, value: Maybe[Value]) -> Maybe[Value]:  #110 (line in Coconut source)
        return value  #110 (line in Coconut source)


    def __visitEnumName__(self, name: str) -> str:  #112 (line in Coconut source)
        return name  #112 (line in Coconut source)


    def __visitEnumDescription__(  #114 (line in Coconut source)
        self,  #115 (line in Coconut source)
        description: Maybe[str]  #116 (line in Coconut source)
        ) -> Maybe[str]:  #117 (line in Coconut source)
        return description  #117 (line in Coconut source)


    #: where a VisitType's methods are used

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #114 (line in Coconut source)

TYPE_LOCATIONS: _coconut.typing.Sequence[DirectiveLocation] = (  #121 (line in Coconut source)
    "OBJECT", "ENUM", "INPUT_OBJECT", "UNION", "SCALAR", "INTERFACE")  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)

#: where a VisitField's are
FIELD_LOCATIONS: _coconut.typing.Sequence[DirectiveLocation] = ("INPUT_FIELD_DEFINITION", "FIELD_DEFINITION")  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)

#: where a VisitEnum's are
ENUM_LOCATIONS: _coconut.typing.Sequence[DirectiveLocation] = ("ENUM_VALUE",)  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


class Prefixes(_coconut.NamedTuple("Prefixes", [("addPrefix", 'str'), ("removePrefix", 'str')]), GQLDirective):  #132 (line in Coconut source)
    """
    data Prefixes = Prefixes {addPrefix :: Text, removePrefix :: Text}
    -- changes the name of a type
    """  #136 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('addPrefix', 'removePrefix')  #132 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #132 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #132 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        addPrefix: str  #132 (line in Coconut source)
        removePrefix: str  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (addPrefix, removePrefix,) = _coconut.data_field_getters(2)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #132 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #132 (line in Coconut source)
        __iter_getitem__ = None  #132 (line in Coconut source)
    __locations__ = TYPE_LOCATIONS  #137 (line in Coconut source)
    __excludeFromSchema__ = True  #138 (line in Coconut source)

    def __visitTypeName__(self, isInput: bool, name: str) -> str:  #140 (line in Coconut source)
        return self.addPrefix + name[len(self.removePrefix):]  #141 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('addPrefix', 'removePrefix'))  #141 (line in Coconut source)

class Suffixes(_coconut.NamedTuple("Suffixes", [("addSuffix", 'str'), ("removeSuffix", 'str')]), GQLDirective):  #144 (line in Coconut source)
    """
    data Suffixes = Suffixes {addSuffix :: Text, removeSuffix :: Text}
    """  #147 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('addSuffix', 'removeSuffix')  #144 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #144 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #144 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        addSuffix: str  #144 (line in Coconut source)
        removeSuffix: str  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (addSuffix, removeSuffix,) = _coconut.data_field_getters(2)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #144 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #144 (line in Coconut source)
        __iter_getitem__ = None  #144 (line in Coconut source)
    __locations__ = TYPE_LOCATIONS  #148 (line in Coconut source)
    __excludeFromSchema__ = True  #149 (line in Coconut source)

    def __visitTypeName__(self, isInput: bool, name: str) -> str:  #151 (line in Coconut source)
        return name[:max(0, len(name) - len(self.removeSuffix))] + self.addSuffix  #152 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('addSuffix', 'removeSuffix'))  #152 (line in Coconut source)

class InputTypeNamespace(_coconut.NamedTuple("InputTypeNamespace", [("inputTypeNamespace", 'str')]), GQLDirective):  #155 (line in Coconut source)
    """
    newtype InputTypeNamespace = InputTypeNamespace {inputTypeNamespace :: Text}
    -- what the type's name starts with as an input, for a type that's an
    --  output too
    """  #160 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('inputTypeNamespace',)  #155 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #155 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #155 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        inputTypeNamespace: str  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputTypeNamespace,) = _coconut.data_field_getters(1)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #155 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #155 (line in Coconut source)
        __iter_getitem__ = None  #155 (line in Coconut source)
    __locations__ = TYPE_LOCATIONS  #161 (line in Coconut source)
    __excludeFromSchema__ = True  #162 (line in Coconut source)

    def __visitTypeName__(self, isInput: bool, name: str) -> str:  #164 (line in Coconut source)
        return self.inputTypeNamespace + name if isInput else name  #165 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputTypeNamespace',))  #165 (line in Coconut source)

class DropNamespace(_coconut.NamedTuple("DropNamespace", [("dropNamespace", 'str')]), GQLDirective):  #168 (line in Coconut source)
    """
    newtype DropNamespace = DropNamespace {dropNamespace :: Text}
    -- what the names of the type's fields, or of an enum's values, start
    --  with, and shouldn't
    """  #173 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('dropNamespace',)  #168 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #168 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #168 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        dropNamespace: str  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dropNamespace,) = _coconut.data_field_getters(1)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #168 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #168 (line in Coconut source)
        __iter_getitem__ = None  #168 (line in Coconut source)
    __locations__ = TYPE_LOCATIONS  #174 (line in Coconut source)
    __excludeFromSchema__ = True  #175 (line in Coconut source)

    def __visitFieldNames__(self, name: str) -> str:  #177 (line in Coconut source)
        _coconut_where_short_0 = self.__visitEnumNames__(name)  #180 (line in Coconut source)

        return (_coconut_where_short_0[:1].lower() + _coconut_where_short_0[1:])  #178 (line in Coconut source)


    def __visitEnumNames__(self, name: str) -> str:  #182 (line in Coconut source)
        return name[len(self.dropNamespace):] if name.startswith(self.dropNamespace) else name  #183 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dropNamespace',))  #183 (line in Coconut source)

class Describe(_coconut.NamedTuple("Describe", [("text", 'str')]), GQLDirective):  #186 (line in Coconut source)
    """
    newtype Describe = Describe {text :: Text}
    -- a description, of anything
    """  #190 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ('text',)  #186 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #186 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #186 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        text: str  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #186 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #186 (line in Coconut source)
        __iter_getitem__ = None  #186 (line in Coconut source)
    __locations__ = (  #191 (line in Coconut source)
        "ENUM_VALUE",  #192 (line in Coconut source)
        "FIELD_DEFINITION",  #193 (line in Coconut source)
        "INPUT_FIELD_DEFINITION",  #194 (line in Coconut source)
        "OBJECT",  #195 (line in Coconut source)
        "ENUM",  #196 (line in Coconut source)
        "INPUT_OBJECT",  #197 (line in Coconut source)
        "UNION",  #198 (line in Coconut source)
        "SCALAR",  #199 (line in Coconut source)
        "INTERFACE",  #200 (line in Coconut source)
        "ARGUMENT_DEFINITION")  #201 (line in Coconut source)

    @_coconut_tco  #204 (line in Coconut source)
    def __visitTypeDescription__(  #204 (line in Coconut source)
        self,  #205 (line in Coconut source)
        description: Maybe[str]  #206 (line in Coconut source)
        ) -> Maybe[str]:  #207 (line in Coconut source)
        return _coconut_tail_call_of(Just)(self.text)  #207 (line in Coconut source)


    @_coconut_tco  #209 (line in Coconut source)
    def __visitFieldDescription__(  #209 (line in Coconut source)
        self,  #210 (line in Coconut source)
        description: Maybe[str]  #211 (line in Coconut source)
        ) -> Maybe[str]:  #212 (line in Coconut source)
        return _coconut_tail_call_of(Just)(self.text)  #212 (line in Coconut source)


    @_coconut_tco  #214 (line in Coconut source)
    def __visitEnumDescription__(  #214 (line in Coconut source)
        self,  #215 (line in Coconut source)
        description: Maybe[str]  #216 (line in Coconut source)
        ) -> Maybe[str]:  #217 (line in Coconut source)
        return _coconut_tail_call_of(Just)(self.text)  #217 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #214 (line in Coconut source)

class Rename(_coconut.NamedTuple("Rename", [("newName", 'str')]), GQLDirective):  #220 (line in Coconut source)
    """
    newtype Rename = Rename {newName :: Text}
    -- another name, for anything
    """  #224 (line in Coconut source)
    __slots__ = ()  #220 (line in Coconut source)
    _coconut_is_data = True  #220 (line in Coconut source)
    __match_args__ = ('newName',)  #220 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #220 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #220 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #220 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #220 (line in Coconut source)
    def __eq__(self, other):  #220 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #220 (line in Coconut source)
    def __hash__(self):  #220 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        newName: str  #220 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #220 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #220 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #220 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #220 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #220 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (newName,) = _coconut.data_field_getters(1)  #220 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #220 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #220 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #220 (line in Coconut source)
        __iter_getitem__ = None  #220 (line in Coconut source)
    __locations__ = (*TYPE_LOCATIONS, *ENUM_LOCATIONS, *FIELD_LOCATIONS)  #225 (line in Coconut source)
    __excludeFromSchema__ = True  #226 (line in Coconut source)

    def __visitTypeName__(self, isInput: bool, name: str) -> str:  #228 (line in Coconut source)
        return self.newName  #228 (line in Coconut source)


    def __visitFieldName__(self, name: str) -> str:  #230 (line in Coconut source)
        return self.newName  #230 (line in Coconut source)


    def __visitEnumName__(self, name: str) -> str:  #232 (line in Coconut source)
        return self.newName  #232 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('newName',))  #232 (line in Coconut source)

class Deprecated(_coconut.NamedTuple("Deprecated", [("reason", 'Maybe[str]')]), GQLDirective):  #235 (line in Coconut source)
    """
    newtype Deprecated = Deprecated {reason :: Maybe Text}
    -- a field, or an enum's value, that shouldn't be used any more
    """  #239 (line in Coconut source)
    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('reason',)  #235 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #235 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #235 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        reason: Maybe[str]  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #235 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #235 (line in Coconut source)
        __iter_getitem__ = None  #235 (line in Coconut source)
    def __new__(cls, reason: Maybe[str]=nothing):  #235 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (reason,))  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #235 (line in Coconut source)
        _field_defaults = {"reason": __new__.__defaults__[0]}  #235 (line in Coconut source)
    __locations__ = ("FIELD_DEFINITION", "ENUM_VALUE")  #240 (line in Coconut source)
    __typeName__ = "deprecated"  #241 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #241 (line in Coconut source)

class DefaultValue(_coconut.NamedTuple("DefaultValue", [("defaultValue", 'Value')]), GQLDirective):  #244 (line in Coconut source)
    """
    newtype DefaultValue = DefaultValue {defaultValue :: Value CONST}
    -- what a field is if it isn't given. A field's default in Coconut means
    --  the same.
    """  #249 (line in Coconut source)
    __slots__ = ()  #244 (line in Coconut source)
    _coconut_is_data = True  #244 (line in Coconut source)
    __match_args__ = ('defaultValue',)  #244 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #244 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #244 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #244 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #244 (line in Coconut source)
    def __eq__(self, other):  #244 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #244 (line in Coconut source)
    def __hash__(self):  #244 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #244 (line in Coconut source)
    if not TYPE_CHECKING:  #244 (line in Coconut source)
        defaultValue: Value  #244 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #244 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #244 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #244 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #244 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #244 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (defaultValue,) = _coconut.data_field_getters(1)  #244 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #244 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #244 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #244 (line in Coconut source)
        __iter_getitem__ = None  #244 (line in Coconut source)
    __locations__ = ("INPUT_FIELD_DEFINITION",)  #250 (line in Coconut source)
    __excludeFromSchema__ = True  #251 (line in Coconut source)

    @_coconut_tco  #253 (line in Coconut source)
    def __visitFieldDefaultValue__(self, value: Maybe[Value]) -> Maybe[Value]:  #253 (line in Coconut source)
        return _coconut_tail_call_of(Just)(self.defaultValue)  #254 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('defaultValue',))  #254 (line in Coconut source)

if TYPE_CHECKING:  #257 (line in Coconut source)
    _Usages = _coconut.TypeAliasType("_Usages", 'T.Mapping[str, _coconut.typing.Sequence[GQLDirective]]')  # type: _coconut.typing.TypeAlias  #257 (line in Coconut source)
else:  #257 (line in Coconut source)
    _Usages = _coconut_type_alias('_Usages', 'T.Mapping[str, _coconut.typing.Sequence[GQLDirective]]', _coconut.globals())  #257 (line in Coconut source)



@_coconut_tco  #260 (line in Coconut source)
def _joined(xs: _Usages, ys: _Usages) -> _Usages:  #260 (line in Coconut source)
    """Later ones are first."""  #261 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #262 (line in Coconut source)
        name: [*ys.get(name, ()), *xs.get(name, ())] for name in {**xs, **ys}})  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #260 (line in Coconut source)


class DirectiveUsages(_coconut.NamedTuple("DirectiveUsages", [("typeDirectives", '_coconut.typing.Sequence[GQLDirective]'), ("fieldDirectives", '_Usages'), ("enumValueDirectives", '_Usages')])):  #267 (line in Coconut source)
    """
    data GDirectiveUsages gql args = GDirectiveUsages
      { typeDirectives :: [GDirectiveUsage gql args],
        fieldDirectives :: HashMap FieldName [GDirectiveUsage gql args],
        enumValueDirectives :: HashMap TypeName [GDirectiveUsage gql args] }
    -- a Monoid
    """  #278 (line in Coconut source)

    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ('typeDirectives', 'fieldDirectives', 'enumValueDirectives')  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        typeDirectives: _coconut.typing.Sequence[GQLDirective]  #267 (line in Coconut source)
        fieldDirectives: _Usages  #267 (line in Coconut source)
        enumValueDirectives: _Usages  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (typeDirectives, fieldDirectives, enumValueDirectives,) = _coconut.data_field_getters(3)  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)
    def __new__(cls,  #267 (line in Coconut source)
        typeDirectives: _coconut.typing.Sequence[GQLDirective]=(),  #268 (line in Coconut source)
        fieldDirectives: _Usages=frozendict(),  #269 (line in Coconut source)
        enumValueDirectives: _Usages=frozendict()):  #270 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (typeDirectives, fieldDirectives, enumValueDirectives))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #267 (line in Coconut source)
        _field_defaults = {"typeDirectives": __new__.__defaults__[0], "fieldDirectives": __new__.__defaults__[1], "enumValueDirectives": __new__.__defaults__[2]}  #267 (line in Coconut source)

    def __mappend__(self, other: DirectiveUsages) -> DirectiveUsages:  #280 (line in Coconut source)
        return DirectiveUsages(  #280 (line in Coconut source)
            [*self.typeDirectives, *other.typeDirectives],  #281 (line in Coconut source)
            _joined(self.fieldDirectives, other.fieldDirectives),  #282 (line in Coconut source)
            _joined(self.enumValueDirectives, other.enumValueDirectives))  #283 (line in Coconut source)


    def __mempty__(self) -> DirectiveUsages:  #286 (line in Coconut source)
        return DirectiveUsages()  #286 (line in Coconut source)


    def all(self) -> _coconut.typing.Sequence[GQLDirective]:  #288 (line in Coconut source)
        return [*flatten(self.enumValueDirectives.values()),  #289 (line in Coconut source)
            *flatten(self.fieldDirectives.values()),  #290 (line in Coconut source)
            *self.typeDirectives]  #291 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('typeDirectives', 'fieldDirectives', 'enumValueDirectives'))  #288 (line in Coconut source)

def typeDirective(x: GQLDirective) -> DirectiveUsages:  #295 (line in Coconut source)
    """
    typeDirective :: DirectiveConstraint a => a -> DirectiveUsages
    """  #298 (line in Coconut source)
    return DirectiveUsages([x,])  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeDirective)  #295 (line in Coconut source)


def fieldDirective(name: str, x: GQLDirective) -> DirectiveUsages:  #302 (line in Coconut source)
    """
    fieldDirective :: DirectiveConstraint a => FieldName -> a -> DirectiveUsages
    -- for the type's field that has this name in Coconut
    """  #306 (line in Coconut source)
    return DirectiveUsages((), frozendict({name: [x,]}))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldDirective)  #302 (line in Coconut source)


def enumDirective(name: str, x: GQLDirective) -> DirectiveUsages:  #310 (line in Coconut source)
    """
    enumDirective :: DirectiveConstraint a => TypeName -> a -> DirectiveUsages
    -- for the constructor with this name
    """  #314 (line in Coconut source)
    return DirectiveUsages((), frozendict(), frozendict({name: [x,]}))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumDirective)  #310 (line in Coconut source)


if TYPE_CHECKING:  #318 (line in Coconut source)
    @_coconut_tco  #318 (line in Coconut source)
    def _usages(x: _coconut.typing.Union[GQLDirective, DirectiveUsages, Mempty]) -> DirectiveUsages:  #318 (line in Coconut source)

        if (_coconut.isinstance)(x, DirectiveUsages):  #320 (line in Coconut source)
            return x  #320 (line in Coconut source)
        if (isinstance)(x, Mempty):  #321 (line in Coconut source)
            return DirectiveUsages()  #321 (line in Coconut source)
        return typeDirective(T.cast(GQLDirective, x))  #322 (line in Coconut source)


else:  #318 (line in Coconut source)
    @_coconut_tco  #318 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[GQLDirective, DirectiveUsages, Mempty]', "return": 'DirectiveUsages'})  #318 (line in Coconut source)
    def _usages(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #318 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #318 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #318 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #318 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #318 (line in Coconut source)
        if not _coconut_match_check_1:  #320 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #320 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #320 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #320 (line in Coconut source)
                if not _coconut_match_kwargs:  #320 (line in Coconut source)
                    _coconut_match_check_1 = True  #320 (line in Coconut source)
            if _coconut_match_check_1:  #320 (line in Coconut source)
                x = _coconut_match_set_name_x  #320 (line in Coconut source)
                if (_coconut.isinstance)(x, DirectiveUsages):  #320 (line in Coconut source)

                    return x  #320 (line in Coconut source)
                else:  #320 (line in Coconut source)
                    _coconut_match_check_1 = False  #320 (line in Coconut source)

        if not _coconut_match_check_1:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #321 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #321 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #321 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #321 (line in Coconut source)
                if not _coconut_match_kwargs:  #321 (line in Coconut source)
                    _coconut_match_check_1 = True  #321 (line in Coconut source)
            if _coconut_match_check_1:  #321 (line in Coconut source)
                x = _coconut_match_set_name_x  #321 (line in Coconut source)
                if (isinstance)(x, Mempty):  #321 (line in Coconut source)

                    return DirectiveUsages()  #321 (line in Coconut source)
                else:  #321 (line in Coconut source)
                    _coconut_match_check_1 = False  #321 (line in Coconut source)

        if not _coconut_match_check_1:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #322 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #322 (line in Coconut source)
                if not _coconut_match_kwargs:  #322 (line in Coconut source)
                    _coconut_match_check_1 = True  #322 (line in Coconut source)
            if _coconut_match_check_1:  #322 (line in Coconut source)
                x = _coconut_match_set_name_x  #322 (line in Coconut source)

                return _coconut_tail_call_of(typeDirective)(T.cast(GQLDirective, x))  #322 (line in Coconut source)



        if _coconut_match_check_1 is False:  #318 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _usages', _coconut_match_args, _coconut_match_kwargs)  #318 (line in Coconut source)




def directives(*xs: T.Any) -> (_coconut.typing.Callable[[type], type]):  #325 (line in Coconut source)
    """
    directives :: f a -> DirectiveUsages
    -- a decorator here, for a data type or a union:

        @directives(Describe("who it is"), fieldDirective("name", Rename("title")))
        data Deity(name: str)
    """  #332 (line in Coconut source)
    found = reduce(DirectiveUsages.__mappend__, map(_usages, xs), DirectiveUsages())  #333 (line in Coconut source)

    def decorate(tp: T.Any) -> T.Any:  #335 (line in Coconut source)
        setattr(tp, "__directives__", found)  # NOQA (declaring them is the point)  #336 (line in Coconut source)
        return tp  #337 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorate, None, lambda: {"T": lambda: T})  #335 (line in Coconut source)


    return decorate  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(directives)  #325 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #347 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #347 (line in Coconut source)
if TYPE_CHECKING:  #347 (line in Coconut source)
    class _coconut_data_fields_Pair(_coconut.typing.Tuple['_coconut_typevar_K_0', '_coconut_typevar_V_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #347 (line in Coconut source)
        __match_args__ = ('key', 'value')  #347 (line in Coconut source)
        def __new__(cls, key: '_coconut_typevar_K_0', value: '_coconut_typevar_V_0'):  #347 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #347 (line in Coconut source)
        @_coconut.property  #347 (line in Coconut source)
        def key(self) -> '_coconut_typevar_K_0':  #347 (line in Coconut source)
            raise _coconut.NotImplementedError()  #347 (line in Coconut source)
        @_coconut.property  #347 (line in Coconut source)
        def value(self) -> '_coconut_typevar_V_0':  #347 (line in Coconut source)
            raise _coconut.NotImplementedError()  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    class _coconut_data_fields_Pair(_coconut.NamedTuple("Pair", [("key", '_coconut_typevar_K_0'), ("value", '_coconut_typevar_V_0')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #347 (line in Coconut source)
        __slots__ = ()  #347 (line in Coconut source)
@directives(  #342 (line in Coconut source)
    InputTypeNamespace("Input"),  #343 (line in Coconut source)
    fieldDirective("key", Rename("_0")),  #344 (line in Coconut source)
    fieldDirective("value", Rename("_1")))  #345 (line in Coconut source)
class Pair(_coconut_data_fields_Pair[_coconut_typevar_K_0, _coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #347 (line in Coconut source)
    """
    data Pair k v = Pair k v
    -- what a pair, or an entry of a mapping, is for GraphQL
    """  #351 (line in Coconut source)


    # Whole APIs:


    __slots__ = ()  #347 (line in Coconut source)
    _coconut_is_data = True  #347 (line in Coconut source)
    __match_args__ = ('key', 'value')  #347 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #347 (line in Coconut source)
    def __eq__(self, other):  #347 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #347 (line in Coconut source)
    def __hash__(self):  #347 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #347 (line in Coconut source)
    if not TYPE_CHECKING:  #347 (line in Coconut source)
        key: _coconut_typevar_K_0  #347 (line in Coconut source)
        value: _coconut_typevar_V_0  #347 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #347 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #347 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #347 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #347 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #347 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #347 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #347 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #347 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #347 (line in Coconut source)

_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #357 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #357 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #357 (line in Coconut source)
if TYPE_CHECKING:  #357 (line in Coconut source)
    class _coconut_data_fields_RootResolver(_coconut.typing.Tuple['_coconut_typevar_Q_0', '_coconut_typevar_M_0', '_coconut_typevar_S_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Q_0, _coconut_typevar_M_0, _coconut_typevar_S_0]):  #357 (line in Coconut source)
        __match_args__ = ('queryResolver', 'mutationResolver', 'subscriptionResolver')  #357 (line in Coconut source)
        def __new__(cls,  #357 (line in Coconut source)
            queryResolver: '_coconut_typevar_Q_0',  #358 (line in Coconut source)
            mutationResolver: '_coconut_typevar_M_0',  #359 (line in Coconut source)
            subscriptionResolver: '_coconut_typevar_S_0'):  #360 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #357 (line in Coconut source)
        @_coconut.property  #357 (line in Coconut source)
        def queryResolver(self) -> '_coconut_typevar_Q_0':  #357 (line in Coconut source)
            raise _coconut.NotImplementedError()  #357 (line in Coconut source)
        @_coconut.property  #357 (line in Coconut source)
        def mutationResolver(self) -> '_coconut_typevar_M_0':  #357 (line in Coconut source)
            raise _coconut.NotImplementedError()  #357 (line in Coconut source)
        @_coconut.property  #357 (line in Coconut source)
        def subscriptionResolver(self) -> '_coconut_typevar_S_0':  #357 (line in Coconut source)
            raise _coconut.NotImplementedError()  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    class _coconut_data_fields_RootResolver(_coconut.NamedTuple("RootResolver", [("queryResolver", '_coconut_typevar_Q_0'), ("mutationResolver", '_coconut_typevar_M_0'), ("subscriptionResolver", '_coconut_typevar_S_0')]), _coconut.typing.Generic[_coconut_typevar_Q_0, _coconut_typevar_M_0, _coconut_typevar_S_0]):  #357 (line in Coconut source)
        __slots__ = ()  #357 (line in Coconut source)
class RootResolver(_coconut_data_fields_RootResolver[_coconut_typevar_Q_0, _coconut_typevar_M_0, _coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_Q_0, _coconut_typevar_M_0, _coconut_typevar_S_0]):  #357 (line in Coconut source)
    """
    data RootResolver m event query mutation subscription = RootResolver
      { queryResolver        :: query (Resolver QUERY event m),
        mutationResolver     :: mutation (Resolver MUTATION event m),
        subscriptionResolver :: subscription (Resolver SUBSCRIPTION event m) }
    -- the values of an API's operations, whose types' fields are theirs
    """  #368 (line in Coconut source)


    __slots__ = ()  #357 (line in Coconut source)
    _coconut_is_data = True  #357 (line in Coconut source)
    __match_args__ = ('queryResolver', 'mutationResolver', 'subscriptionResolver')  #357 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #357 (line in Coconut source)
    def __eq__(self, other):  #357 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #357 (line in Coconut source)
    def __hash__(self):  #357 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #357 (line in Coconut source)
    if not TYPE_CHECKING:  #357 (line in Coconut source)
        queryResolver: _coconut_typevar_Q_0  #357 (line in Coconut source)
        mutationResolver: _coconut_typevar_M_0  #357 (line in Coconut source)
        subscriptionResolver: _coconut_typevar_S_0  #357 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #357 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #357 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #357 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #357 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #357 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #357 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (queryResolver, mutationResolver, subscriptionResolver,) = _coconut.data_field_getters(3)  #357 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #357 (line in Coconut source)
    def __new__(cls,  #357 (line in Coconut source)
        queryResolver: _coconut_typevar_Q_0,  #358 (line in Coconut source)
        mutationResolver: _coconut_typevar_M_0=T.cast(T.Any, Undefined()),  #359 (line in Coconut source)
        subscriptionResolver: _coconut_typevar_S_0=T.cast(T.Any, Undefined())):  #360 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (queryResolver, mutationResolver, subscriptionResolver))  #357 (line in Coconut source)
    if not TYPE_CHECKING:  #357 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #357 (line in Coconut source)
        _field_defaults = {"mutationResolver": __new__.__defaults__[0], "subscriptionResolver": __new__.__defaults__[1]}  #357 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('queryResolver', 'mutationResolver', 'subscriptionResolver'))  #357 (line in Coconut source)

class NamedResolvers(_coconut.NamedTuple("NamedResolvers", [("query", 'T.Any'), ("mutation", 'T.Any'), ("subscription", 'T.Any')])):  #371 (line in Coconut source)
    """
    data NamedResolvers m event query mutation subscription = NamedResolvers
    -- the types of an API's operations, which find their values themselves:

    class ResolveNamed m a where
      type Dep a
      resolveBatched :: [Dep a] -> m [Maybe a]
      resolveNamed   :: Dep a -> m a

    A type has one of these as a static method called __resolveBatched__ or
    __resolveNamed__, and the annotation of its parameter says what
    identifies its values. The query's is ().
    """  #388 (line in Coconut source)


    __slots__ = ()  #371 (line in Coconut source)
    _coconut_is_data = True  #371 (line in Coconut source)
    __match_args__ = ('query', 'mutation', 'subscription')  #371 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #371 (line in Coconut source)
    def __eq__(self, other):  #371 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #371 (line in Coconut source)
    def __hash__(self):  #371 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #371 (line in Coconut source)
        query: T.Any  #371 (line in Coconut source)
        mutation: T.Any  #371 (line in Coconut source)
        subscription: T.Any  #371 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #371 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #371 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #371 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #371 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #371 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (query, mutation, subscription,) = _coconut.data_field_getters(3)  #371 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #371 (line in Coconut source)
    def __new__(cls,  #371 (line in Coconut source)
        query: T.Any,  #372 (line in Coconut source)
        mutation: T.Any=Undefined,  #373 (line in Coconut source)
        subscription: T.Any=Undefined):  #374 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (query, mutation, subscription))  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #371 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #371 (line in Coconut source)
        _field_defaults = {"mutation": __new__.__defaults__[0], "subscription": __new__.__defaults__[1]}  #371 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('query', 'mutation', 'subscription'))  #371 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #391 (line in Coconut source)
if TYPE_CHECKING:  #391 (line in Coconut source)
    class _coconut_data_fields_NamedResolverT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #391 (line in Coconut source)
        __match_args__ = ('dependency',)  #391 (line in Coconut source)
        def __new__(cls, dependency: 'T.Any') -> 'NamedResolverT[_coconut.typing.Any]':  #391 (line in Coconut source)
            raise _coconut.NotImplementedError()  #391 (line in Coconut source)
        @_coconut.property  #391 (line in Coconut source)
        def dependency(self) -> 'T.Any':  #391 (line in Coconut source)
            raise _coconut.NotImplementedError()  #391 (line in Coconut source)
else:  #391 (line in Coconut source)
    class _coconut_data_fields_NamedResolverT(_coconut.NamedTuple("NamedResolverT", [("dependency", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #391 (line in Coconut source)
        __slots__ = ()  #391 (line in Coconut source)
class NamedResolverT(_coconut_data_fields_NamedResolverT[_coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #391 (line in Coconut source)
    """
    data NamedResolverT m a where
      NamedResolverT :: ResolveNamed m a => m (NamedRef a) -> NamedResolverT m a
    """  #395 (line in Coconut source)


    __slots__ = ()  #391 (line in Coconut source)
    _coconut_is_data = True  #391 (line in Coconut source)
    __match_args__ = ('dependency',)  #391 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #391 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #391 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #391 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #391 (line in Coconut source)
    def __eq__(self, other):  #391 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #391 (line in Coconut source)
    def __hash__(self):  #391 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #391 (line in Coconut source)
    if not TYPE_CHECKING:  #391 (line in Coconut source)
        dependency: T.Any  #391 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #391 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #391 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #391 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #391 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #391 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #391 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dependency,) = _coconut.data_field_getters(1)  #391 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #391 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #391 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #391 (line in Coconut source)
        __iter_getitem__ = None  #391 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dependency',))  #391 (line in Coconut source)

def resolve(dependency: T.Any) -> NamedResolverT[T.Any]:  #398 (line in Coconut source)
    """
    resolve :: ResolveNamed m (Target a) => m (NamedRef a) -> NamedResolverT m a
    -- what's identified by an action's result, or all that a list's elements
    --  identify, which the field's type finds
    """  #403 (line in Coconut source)
    return NamedResolverT(dependency)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolve)  #398 (line in Coconut source)


def constRes(x: T.Any) -> T.Any:  #407 (line in Coconut source)
    """
    constRes :: MonadResolver m => b -> a -> m b
    """  #410 (line in Coconut source)
    return lambda _: pure(x)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constRes)  #407 (line in Coconut source)


__all__ = [  #414 (line in Coconut source)
    "Arg",  #415 (line in Coconut source)
    "constRes",  #416 (line in Coconut source)
    "DefaultValue",  #417 (line in Coconut source)
    "Deprecated",  #418 (line in Coconut source)
    "Describe",  #419 (line in Coconut source)
    "directives",  #420 (line in Coconut source)
    "DirectiveUsages",  #421 (line in Coconut source)
    "DropNamespace",  #422 (line in Coconut source)
    "ENUM_LOCATIONS",  #423 (line in Coconut source)
    "enumDirective",  #424 (line in Coconut source)
    "FIELD_LOCATIONS",  #425 (line in Coconut source)
    "fieldDirective",  #426 (line in Coconut source)
    "GQLDirective",  #427 (line in Coconut source)
    "ID",  #428 (line in Coconut source)
    "InputTypeNamespace",  #429 (line in Coconut source)
    "NamedResolvers",  #430 (line in Coconut source)
    "NamedResolverT",  #431 (line in Coconut source)
    "Pair",  #432 (line in Coconut source)
    "Prefixes",  #433 (line in Coconut source)
    "Rename",  #434 (line in Coconut source)
    "resolve",  #435 (line in Coconut source)
    "ResolveInterface",  #436 (line in Coconut source)
    "ResolveType",  #437 (line in Coconut source)
    "RootResolver",  #438 (line in Coconut source)
    "Suffixes",  #439 (line in Coconut source)
    "TYPE_LOCATIONS",  #440 (line in Coconut source)
    "typeDirective",  #441 (line in Coconut source)
    "TypeGuard",  #442 (line in Coconut source)
    "Undefined"]  #443 (line in Coconut source)
