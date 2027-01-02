#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x886e9636

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Fields/ParseResult.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Fields.ParseResult: the results of reading files, which can go on
after an error, to find others, and which collect warnings.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Distribution.Parsec.Error import PError  #8 (line in Coconut source)
from prelude.Distribution.Parsec.Error import PErrorWithSource  #8 (line in Coconut source)
from prelude.Distribution.Parsec.Position import Position  #9 (line in Coconut source)
from prelude.Distribution.Parsec.Position import zeroPos  #9 (line in Coconut source)
from prelude.Distribution.Parsec.Source import PKnownSource  #10 (line in Coconut source)
from prelude.Distribution.Parsec.Source import PUnknownSource  #10 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWarnType  #11 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWarning  #11 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWarningWithSource  #11 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #12 (line in Coconut source)
from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Nothing  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #47 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_ParseResult(_coconut.typing.Tuple['Maybe[_coconut_typevar_A_0]', '_coconut.typing.Sequence[PWarningWithSource[T.Any]]', '_coconut.typing.Sequence[PErrorWithSource[T.Any]]', 'Maybe[Version]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ('value', 'warnings', 'errors', 'version')  #28 (line in Coconut source)
        def __new__(cls,  #28 (line in Coconut source)
            value: 'Maybe[_coconut_typevar_A_0]',  #29 (line in Coconut source)
            warnings: '_coconut.typing.Sequence[PWarningWithSource[T.Any]]',  #30 (line in Coconut source)
            errors: '_coconut.typing.Sequence[PErrorWithSource[T.Any]]',  #31 (line in Coconut source)
            version: 'Maybe[Version]'):  #32 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def value(self) -> 'Maybe[_coconut_typevar_A_0]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def warnings(self) -> '_coconut.typing.Sequence[PWarningWithSource[T.Any]]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def errors(self) -> '_coconut.typing.Sequence[PErrorWithSource[T.Any]]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def version(self) -> 'Maybe[Version]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_ParseResult(_coconut.NamedTuple("ParseResult", [("value", 'Maybe[_coconut_typevar_A_0]'), ("warnings", '_coconut.typing.Sequence[PWarningWithSource[T.Any]]'), ("errors", '_coconut.typing.Sequence[PErrorWithSource[T.Any]]'), ("version", 'Maybe[Version]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class ParseResult(_coconut_data_fields_ParseResult[_coconut_typevar_A_0],  #28 (line in Coconut source)
    Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    newtype ParseResult src a deriving (Functor, Applicative, Monad)
    -- a value, if anything can go on from here, and everything that was found
    --  on the way to it, the newest first. There's only a result in the end if
    --  there aren't any errors
    """  #39 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('value', 'warnings', 'errors', 'version')  #28 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #28 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #28 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        value: Maybe[_coconut_typevar_A_0]  #28 (line in Coconut source)
        warnings: _coconut.typing.Sequence[PWarningWithSource[T.Any]]  #28 (line in Coconut source)
        errors: _coconut.typing.Sequence[PErrorWithSource[T.Any]]  #28 (line in Coconut source)
        version: Maybe[Version]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, warnings, errors, version,) = _coconut.data_field_getters(4)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #28 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #28 (line in Coconut source)
        __iter_getitem__ = None  #28 (line in Coconut source)
    def __new__(cls,  #28 (line in Coconut source)
        value: Maybe[_coconut_typevar_A_0],  #29 (line in Coconut source)
        warnings: _coconut.typing.Sequence[PWarningWithSource[T.Any]]=(),  #30 (line in Coconut source)
        errors: _coconut.typing.Sequence[PErrorWithSource[T.Any]]=(),  #31 (line in Coconut source)
        version: Maybe[Version]=nothing):  #32 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (value, warnings, errors, version))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #28 (line in Coconut source)
        _field_defaults = {"warnings": __new__.__defaults__[0], "errors": __new__.__defaults__[1], "version": __new__.__defaults__[2]}  #28 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> ParseResult[_coconut_typevar_B_0]:  #41 (line in Coconut source)
        return ParseResult(self.value.__fmap__(func), self.warnings, self.errors, self.version)  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> ParseResult[_coconut_typevar_B_1]:  #45 (line in Coconut source)
        return ParseResult(Just(x))  #45 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ParseResult[_coconut_typevar_B_2]]) -> ParseResult[_coconut_typevar_B_2]:  #47 (line in Coconut source)
        _coconut_case_match_to_0 = self.value  #48 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
        if TYPE_CHECKING:  #49 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #49 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #49 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #49 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #49 (line in Coconut source)
                _coconut_case_match_check_0 = True  #49 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #49 (line in Coconut source)
            return ParseResult(nothing, self.warnings, self.errors, self.version)  #50 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #51 (line in Coconut source)
                x = _coconut.unmatched  #51 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #51 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #51 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #51 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_case_match_check_0:  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #51 (line in Coconut source)
                after = func(x)  #52 (line in Coconut source)
                return ParseResult(  #53 (line in Coconut source)
                    after.value,  #54 (line in Coconut source)
                    [*after.warnings, *self.warnings],  #55 (line in Coconut source)
                    [*after.errors, *self.errors],  #56 (line in Coconut source)
                    after.version or self.version)  #57 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #48 (line in Coconut source)
                    _coconut.match_already_handled()  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #48 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #48 (line in Coconut source)
                assert not _coconut.isinstance(self.value, (_coconut.unhandled_data_type(Nothing, 0)[0] or Nothing, _coconut.unhandled_data_type(Just, 1)[0] or Just))  #48 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'warnings', 'errors', 'version'))  #53 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #61 (line in Coconut source)

def runParseResult(  #61 (line in Coconut source)
    result: ParseResult[_coconut_typevar_A_1]) -> (  #62 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Sequence[PWarningWithSource[T.Any]],  #64 (line in Coconut source)
    Either[(_coconut.typing.Tuple[Maybe[Version], _coconut.typing.Sequence[PErrorWithSource[T.Any]]]), _coconut_typevar_A_1]]):  #65 (line in Coconut source)
    """
    runParseResult :: ParseResult src a
        -> ( [PWarningWithSource src]
           , Either (Maybe Version, NonEmpty (PErrorWithSource src)) a )
    -- the version is that of the format, if it could be found
    """  #72 (line in Coconut source)
    return (  #73 (line in Coconut source)
        sorted(result.warnings, key=((lambda _coconut_obj: _coconut_obj.pwarning.pwarningPosition) if TYPE_CHECKING else _coconut.operator.attrgetter("pwarning.pwarningPosition"))),  #74 (line in Coconut source)
        Left((result.version, result.errors))  #75 (line in Coconut source)
        if result.errors  #76 (line in Coconut source)
        else maybe(Left((result.version, [_PANIC,])), Right, result.value))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParseResult)  #61 (line in Coconut source)


_PANIC = PErrorWithSource(PUnknownSource(), PError(zeroPos, "panic"))  #81 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def _and_then(  #84 (line in Coconut source)
    action: _coconut.typing.Callable[[T.Any], ParseResult[_coconut_typevar_A_2]],  #85 (line in Coconut source)
    done: ParseResult[T.List[_coconut_typevar_A_2]],  #86 (line in Coconut source)
    x: T.Any  #87 (line in Coconut source)
    ) -> ParseResult[T.List[_coconut_typevar_A_2]]:  #88 (line in Coconut source)
    return _coconut_tail_call_of(done.__bind__)(lambda xs: action(x).__fmap__(lambda new: [*xs, new]))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_then)  #84 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #92 (line in Coconut source)

def _traverse(  #92 (line in Coconut source)
    action: _coconut.typing.Callable[[_coconut_typevar_A_3], ParseResult[_coconut_typevar_B_3]],  #93 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_A_3]  #94 (line in Coconut source)
    ) -> ParseResult[T.List[_coconut_typevar_B_3]]:  #95 (line in Coconut source)
    """
    Each of the results, up to the first fatal error.
    """  #98 (line in Coconut source)
    return reduce(_coconut_partial(_and_then, action), xs, ParseResult(Just(T.cast(T.Any, []))))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_traverse)  #92 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #102 (line in Coconut source)

def recoverWith(result: ParseResult[_coconut_typevar_A_4], default: _coconut_typevar_B_4) -> ParseResult[_coconut.Union[_coconut_typevar_A_4, _coconut_typevar_B_4]]:  #102 (line in Coconut source)
    """
    recoverWith :: ParseResult src a -> a -> ParseResult src a
    -- goes on with a value after a fatal error, which is still there
    """  #106 (line in Coconut source)
    return ParseResult(  #107 (line in Coconut source)
        result.value or Just(default), result.warnings, result.errors, result.version)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recoverWith)  #102 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def withoutWarnings(result: ParseResult[_coconut_typevar_A_5]) -> ParseResult[_coconut_typevar_A_5]:  #112 (line in Coconut source)
    """
    withoutWarnings :: ParseResult src a -> ParseResult src a
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(result._replace)(warnings=())  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutWarnings)  #112 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #119 (line in Coconut source)

def withSource(source: T.Any, result: ParseResult[_coconut_typevar_A_6]) -> ParseResult[_coconut_typevar_A_6]:  #119 (line in Coconut source)
    """
    withSource :: src -> ParseResult src a -> ParseResult src a
    -- says where the errors and warnings that don't say it yet are
    """  #123 (line in Coconut source)
    return ParseResult(  #124 (line in Coconut source)
        result.value, [  #125 (line in Coconut source)
            w._replace(pwarningSource=PKnownSource(source))  #127 (line in Coconut source)
            if w.pwarningSource == PUnknownSource()  #128 (line in Coconut source)
            else w  #129 (line in Coconut source)
            for w in result.warnings], [  #130 (line in Coconut source)
            e._replace(perrorSource=PKnownSource(source))  #133 (line in Coconut source)
            if e.perrorSource == PUnknownSource()  #134 (line in Coconut source)
            else e  #135 (line in Coconut source)
            for e in result.errors],  #136 (line in Coconut source)
        result.version)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSource)  #119 (line in Coconut source)


def setCabalSpecVersion(version: Maybe[Version]) -> ParseResult[Unit]:  #142 (line in Coconut source)
    """
    setCabalSpecVersion :: Maybe Version -> ParseResult src ()
    """  #145 (line in Coconut source)
    return ParseResult(Just(()), (), (), version)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCabalSpecVersion)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def parseWarning(pos: Position, kind: PWarnType, msg: str) -> ParseResult[Unit]:  #149 (line in Coconut source)
    """
    parseWarning :: Position -> PWarnType -> String -> ParseResult src ()
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(parseWarnings)([PWarning(kind, pos, msg),])  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseWarning)  #149 (line in Coconut source)


def parseWarnings(warnings: _coconut.typing.Sequence[PWarning]) -> ParseResult[Unit]:  #156 (line in Coconut source)
    """
    parseWarnings :: [PWarning] -> ParseResult src ()
    """  #159 (line in Coconut source)
    return ParseResult(Just(()), [PWarningWithSource(PUnknownSource(), w) for w in warnings])  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseWarnings)  #156 (line in Coconut source)


def parseFailure(pos: Position, msg: str) -> ParseResult[Unit]:  #163 (line in Coconut source)
    """
    parseFailure :: Position -> String -> ParseResult src ()
    -- an error that doesn't stop anything else from being looked at
    """  #167 (line in Coconut source)
    return ParseResult(Just(()), (), [PErrorWithSource(PUnknownSource(), PError(pos, msg)),])  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFailure)  #163 (line in Coconut source)


def parseFatalFailure(pos: Position, msg: str) -> ParseResult[T.Any]:  #171 (line in Coconut source)
    """
    parseFatalFailure :: Position -> String -> ParseResult src a
    """  #174 (line in Coconut source)
    return ParseResult(nothing, (), [PErrorWithSource(PUnknownSource(), PError(pos, msg)),])  #175 (line in Coconut source)


#: parseFatalFailure' :: ParseResult src a
#: -- stops after other errors
if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFatalFailure)  #171 (line in Coconut source)


parseFatalFailure_: ParseResult[T.Any] = ParseResult(nothing)  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #190 (line in Coconut source)
def liftParseResult(  #183 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_7], IO[ParseResult[_coconut_typevar_B_5]]],  #184 (line in Coconut source)
    result: ParseResult[_coconut_typevar_A_7]  #185 (line in Coconut source)
    ) -> IO[ParseResult[_coconut_typevar_B_5]]:  #186 (line in Coconut source)
    """
    liftParseResult :: (a -> IO (ParseResult src b)) -> ParseResult src a
        -> IO (ParseResult src b)
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #191 (line in Coconut source)
        IO.__pure__(T.cast(T.Any, result)),  #192 (line in Coconut source)
        lambda x: func(x).__fmap__(lambda after: result.__bind__(const(after))),  #193 (line in Coconut source)
        result.value)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftParseResult)  #183 (line in Coconut source)


__all__ = [  #198 (line in Coconut source)
    "liftParseResult",  #199 (line in Coconut source)
    "parseFailure",  #200 (line in Coconut source)
    "parseFatalFailure",  #201 (line in Coconut source)
    "parseFatalFailure_",  #202 (line in Coconut source)
    "ParseResult",  #203 (line in Coconut source)
    "parseWarning",  #204 (line in Coconut source)
    "parseWarnings",  #205 (line in Coconut source)
    "recoverWith",  #206 (line in Coconut source)
    "runParseResult",  #207 (line in Coconut source)
    "setCabalSpecVersion",  #208 (line in Coconut source)
    "withoutWarnings",  #209 (line in Coconut source)
    "withSource"]  #210 (line in Coconut source)
