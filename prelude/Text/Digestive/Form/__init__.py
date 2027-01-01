#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb720fdd

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Text/Digestive/Form/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Digestive.Form (the digestive-functors package): forms, and what's made
of what's sent.

    data User(name: str, mail: str, age: Maybe[int])

    userForm = record(
        User,
        name=text() |> check$("Name can't be empty", bool),
        mail=text() |> check$("Not a valid email address", ("@" in .)),
        age=optionalStringRead(int, "Age isn't a number"),
    )

record isn't in Haskell, where that's written with <$> and <*>, as it can be
here, with ref(name, form) or name ~> form for Haskell's name .: form:

    span = liftA2(Span, "from" ~> dateFormlet("%F"), "to" ~> dateFormlet("%F"))

Most take a default, a Maybe, last. A choice's default is one of its values,
and that of a function whose name ends with _ (a prime in Haskell) is its
position in the list instead. Functions that read a value take its type first.

An error can be anything that's a Monoid, such as a str, a list of them, or
an HtmlT. check, validate, and others change a form's value or give an error,
and checkM and validateM can do that in the monad that the form is run in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #28 (line in Coconut source)

from prelude.base.classes import asTypeOf  #30 (line in Coconut source)
from prelude.base.classes import fmap  #30 (line in Coconut source)
from prelude.base.classes import liftA2  #30 (line in Coconut source)
from prelude.base.classes import pure  #30 (line in Coconut source)
from prelude.base.show import show  #31 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import error  #32 (line in Coconut source)
from prelude.base.types import maybe  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #33 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #34 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #35 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #35 (line in Coconut source)
from prelude.Data.Time.Format import parseTimeM  #35 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import localTimeToUTC  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToLocalTime  #36 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import Bool  #39 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import Choice  #39 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import File  #39 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import Groups  #39 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import Singleton  #39 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import Text  #39 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import choicesOf  #39 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import Disabled  #48 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import Form  #48 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import _List  #48 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import _Lone  #48 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import _Metadata  #48 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import monadic  #48 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import ref  #48 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import transform  #48 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import _coconut_op_U7e_U3e  #48 (line in Coconut source)
from prelude.Text.Digestive.Form.List import indicesRef  #51 (line in Coconut source)
from prelude.Text.Digestive.Form.List import parseIndices  #51 (line in Coconut source)
from prelude.Text.Digestive.Form.List import unparseIndices  #51 (line in Coconut source)
from prelude.Text.Digestive.Ref import makeRefs  #52 (line in Coconut source)
from prelude.Text.Digestive.Types import Error  #53 (line in Coconut source)
from prelude.Text.Digestive.Types import Result  #53 (line in Coconut source)
from prelude.Text.Digestive.Types import Success  #53 (line in Coconut source)
from prelude.Text.Read import readMaybe  #54 (line in Coconut source)
from prelude.typevars import TypeForm  #55 (line in Coconut source)

#: type Formlet v m a = Maybe a -> Form v m a
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #58 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    Formlet = _coconut.TypeAliasType("Formlet", '_coconut.typing.Callable[[Maybe[_coconut_typevar_A_0]], Form[_coconut_typevar_V_0, _coconut_typevar_A_0]]', type_params=(_coconut_typevar_V_0, _coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    Formlet = _coconut_type_alias('Formlet', '_coconut.typing.Callable[[Maybe[_coconut_typevar_A_0]], Form[_coconut_typevar_V_0, _coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_V_0, _coconut_typevar_A_0,))  #58 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def record(make: _coconut.typing.Callable[..., _coconut_typevar_A_1], /, **forms: Form[T.Any, T.Any]) -> Form[T.Any, _coconut_typevar_A_1]:  #61 (line in Coconut source)
    """
    A form with a part for each argument of a function or data type, which has
    the argument's name: record(User, name=text()) is fmap(User, "name" ~> text()).
    """  #65 (line in Coconut source)
    _coconut_where_parts_0: T.Any = reduce(_with_part, forms.items(), _Lone(Singleton(())))  #67 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_parts_0.__fmap__)(lambda values: make(**dict(zip(forms, values))))  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #61 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _with_part(made: T.Any, named: (_coconut.typing.Tuple[str, Form[T.Any, T.Any]])) -> T.Any:  #70 (line in Coconut source)
    def _coconut_lambda_0(values: T.Any, x: T.Any):  #71 (line in Coconut source)
        return (*values, x)  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T})  #71 (line in Coconut source)



    return _coconut_tail_call_of(liftA2)((_coconut_lambda_0), made, ref(*named))  #71 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_part)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def text(default: Maybe[str]=nothing) -> Form[T.Any, str]:  #77 (line in Coconut source)
    """
    text :: (Monad m, Monoid v) => Formlet v m Text
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(_Lone)(Text(maybe("", ident, default)))  #81 (line in Coconut source)


#: string :: (Monad m, Monoid v) => Formlet v m String
#: -- (the same, since a str is both)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #77 (line in Coconut source)


string = text  #86 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def stringRead(  #89 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_2],  #90 (line in Coconut source)
    err: T.Any,  #91 (line in Coconut source)
    default: Maybe[_coconut_typevar_A_2]=nothing  #92 (line in Coconut source)
    ) -> Form[T.Any, _coconut_typevar_A_2]:  #93 (line in Coconut source)
    """
    stringRead :: (Monad m, Monoid v, Read a, Show a) => v -> Formlet v m a
    -- a value as read reads it: stringRead(int, "Not a number")
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(validate)(_coconut_partial(_read, tp, err), text(fmap(show, default)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringRead)  #89 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def _read(tp: TypeForm[_coconut_typevar_A_3], err: T.Any, s: str) -> Result[T.Any, _coconut_typevar_A_3]:  #101 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Error(err), Success, readMaybe(s, tp))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #101 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def optionalText(default: Maybe[str]=nothing) -> Form[T.Any, Maybe[str]]:  #105 (line in Coconut source)
    """
    optionalText :: (Monad m, Monoid v) => Maybe Text -> Form v m (Maybe Text)
    -- nothing if it's left empty
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(text(default).__fmap__)(lambda s: Just(s) if s else nothing)  #110 (line in Coconut source)


#: optionalString :: (Monad m, Monoid v) => Maybe String -> Form v m (Maybe String)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalText)  #105 (line in Coconut source)


optionalString = optionalText  #114 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def optionalStringRead(  #117 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_4],  #118 (line in Coconut source)
    err: T.Any,  #119 (line in Coconut source)
    default: Maybe[_coconut_typevar_A_4]=nothing  #120 (line in Coconut source)
    ) -> Form[T.Any, Maybe[_coconut_typevar_A_4]]:  #121 (line in Coconut source)
    """
    optionalStringRead :: (Monad m, Monoid v, Read a, Show a) => v -> Maybe a -> Form v m (Maybe a)
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(validateOptional)(_coconut_partial(_read, tp, err), optionalText(fmap(show, default)))  #125 (line in Coconut source)


# Choices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalStringRead)  #117 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #131 (line in Coconut source)
if TYPE_CHECKING:  #131 (line in Coconut source)
    _Choices = _coconut.TypeAliasType("_Choices", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_5, T.Any])]', type_params=(_coconut_typevar_A_5,))  # type: _coconut.typing.TypeAlias  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    _Choices = _coconut_type_alias('_Choices', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_5, T.Any])]', _coconut.globals(), None, None, (_coconut_typevar_A_5,))  #131 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #132 (line in Coconut source)
if TYPE_CHECKING:  #132 (line in Coconut source)
    _Named = _coconut.TypeAliasType("_Named", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, (_coconut.typing.Tuple[_coconut_typevar_A_6, T.Any])])]', type_params=(_coconut_typevar_A_6,))  # type: _coconut.typing.TypeAlias  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    _Named = _coconut_type_alias('_Named', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, (_coconut.typing.Tuple[_coconut_typevar_A_6, T.Any])])]', _coconut.globals(), None, None, (_coconut_typevar_A_6,))  #132 (line in Coconut source)



def _positions(items: _Named[T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[int]:  #135 (line in Coconut source)
    """Where some values are among the choices, without those that aren't."""  #136 (line in Coconut source)
    _coconut_where_values_0 = [value for _, (value, _) in items]  #142 (line in Coconut source)


    return [  #137 (line in Coconut source)
        found  #138 (line in Coconut source)
        for x in xs  #139 (line in Coconut source)
        for found in [i for i, value in enumerate(_coconut_where_values_0) if value == x][:1]]  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positions)  #135 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _position(items: _Named[T.Any], default: Maybe[T.Any]) -> Maybe[int]:  #145 (line in Coconut source)
    _coconut_where_found_0 = _positions(items, list(default.__toList__()))  #147 (line in Coconut source)


    if _coconut_where_found_0:  #146 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_found_0[0])  #146 (line in Coconut source)
    return nothing  #146 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #145 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def choice(items: _Choices[_coconut_typevar_A_7], default: Maybe[_coconut_typevar_A_7]=nothing) -> Form[T.Any, _coconut_typevar_A_7]:  #150 (line in Coconut source)
    """
    choice :: (Eq a, Monad m, Monoid v) => [(a, v)] -> Formlet v m a
    -- one of some values, each with how it's shown; without a default, it's the first
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(choiceWith)(list(zip(makeRefs, items)), default)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #150 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def choice_(items: _Choices[_coconut_typevar_A_8], default: Maybe[int]=nothing) -> Form[T.Any, _coconut_typevar_A_8]:  #158 (line in Coconut source)
    """
    choice' :: (Monad m, Monoid v) => [(a, v)] -> Maybe Int -> Form v m a
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(choiceWith_)(list(zip(makeRefs, items)), default)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice_)  #158 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def choiceWith(items: _Named[_coconut_typevar_A_9], default: Maybe[_coconut_typevar_A_9]=nothing) -> Form[T.Any, _coconut_typevar_A_9]:  #165 (line in Coconut source)
    """
    choiceWith :: (Eq a, Monad m, Monoid v) => [(Text, (a, v))] -> Formlet v m a
    -- with a name for each, which is what's sent, rather than its position,
    --  which could have changed by then
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(choiceWith_)(items, _position(items, default))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choiceWith)  #165 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def choiceWith_(items: _Named[_coconut_typevar_A_10], default: Maybe[int]=nothing) -> Form[T.Any, _coconut_typevar_A_10]:  #174 (line in Coconut source)
    """
    choiceWith' :: (Monad m, Monoid v) => [(Text, (a, v))] -> Maybe Int -> Form v m a
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)([("", items),], default)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choiceWith_)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _one_of(groups: Groups, default: Maybe[int]) -> Form[T.Any, T.Any]:  #181 (line in Coconut source)
    _coconut_where_choices_0 = choicesOf(groups)  #188 (line in Coconut source)
    _coconut_where_i_0 = maybe(0, ident, default)  #189 (line in Coconut source)


    if _coconut_where_choices_0:  #182 (line in Coconut source)
        return _coconut_tail_call_of(_Lone(Choice(groups, [_coconut_where_i_0,])).__fmap__)(  #182 (line in Coconut source)
                lambda found: found[0][0] if found else _coconut_where_choices_0[_coconut_where_i_0][1][0])  #183 (line in Coconut source)
    return _coconut_tail_call_of(error)("choice expects a list with at least one item in it")  #186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_of)  #181 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def _some_of(groups: Groups, defaults: _coconut.typing.Sequence[int]) -> Form[T.Any, T.Any]:  #192 (line in Coconut source)
    return _coconut_tail_call_of(_Lone(Choice(groups, defaults)).__fmap__)(lambda found: [x for x, _ in found])  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some_of)  #192 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #196 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def choiceMultiple(  #196 (line in Coconut source)
    items: _Choices[_coconut_typevar_A_11],  #197 (line in Coconut source)
    default: Maybe[_coconut.typing.Sequence[_coconut_typevar_A_11]]=nothing  #198 (line in Coconut source)
    ) -> Form[T.Any, T.List[_coconut_typevar_A_11]]:  #199 (line in Coconut source)
    """
    choiceMultiple :: (Eq a, Monad m, Monoid v) => [(a, v)] -> Formlet v m [a]
    -- any number of them
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(choiceWithMultiple)(list(zip(makeRefs, items)), default)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choiceMultiple)  #196 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def choiceMultiple_(  #207 (line in Coconut source)
    items: _Choices[_coconut_typevar_A_12],  #208 (line in Coconut source)
    default: Maybe[_coconut.typing.Sequence[int]]=nothing  #209 (line in Coconut source)
    ) -> Form[T.Any, T.List[_coconut_typevar_A_12]]:  #210 (line in Coconut source)
    """
    choiceMultiple' :: (Monad m, Monoid v) => [(a, v)] -> Maybe [Int] -> Form v m [a]
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(choiceWithMultiple_)(list(zip(makeRefs, items)), default)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choiceMultiple_)  #207 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #223 (line in Coconut source)
def choiceWithMultiple(  #217 (line in Coconut source)
    items: _Named[_coconut_typevar_A_13],  #218 (line in Coconut source)
    default: Maybe[_coconut.typing.Sequence[_coconut_typevar_A_13]]=nothing  #219 (line in Coconut source)
    ) -> Form[T.Any, T.List[_coconut_typevar_A_13]]:  #220 (line in Coconut source)
    """
    choiceWithMultiple :: (Eq a, Monad m, Monoid v) => [(Text, (a, v))] -> Formlet v m [a]
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(groupedChoiceWithMultiple)([("", items),], default)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choiceWithMultiple)  #217 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #227 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def choiceWithMultiple_(  #227 (line in Coconut source)
    items: _Named[_coconut_typevar_A_14],  #228 (line in Coconut source)
    default: Maybe[_coconut.typing.Sequence[int]]=nothing  #229 (line in Coconut source)
    ) -> Form[T.Any, T.List[_coconut_typevar_A_14]]:  #230 (line in Coconut source)
    """
    choiceWithMultiple' :: (Monad m, Monoid v) => [(Text, (a, v))] -> Maybe [Int] -> Form v m [a]
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(groupedChoiceWithMultiple_)([("", items),], default)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choiceWithMultiple_)  #227 (line in Coconut source)


def _named(groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _Choices[T.Any]])]) -> Groups:  #237 (line in Coconut source)
    """Numbers the choices, through all of the groups."""  #238 (line in Coconut source)
    _coconut_where_starts_0 = scan((_coconut.operator.add), [len(items) for _, items in groups], 0)  #243 (line in Coconut source)


    return [  #239 (line in Coconut source)
        (group, [(str(start + i), item) for i, item in enumerate(items)])  #240 (line in Coconut source)
        for (group, items), start in zip(groups, _coconut_where_starts_0)]  #241 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #237 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def groupedChoice(  #246 (line in Coconut source)
    groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _Choices[_coconut_typevar_A_15]])],  #247 (line in Coconut source)
    default: Maybe[_coconut_typevar_A_15]=nothing  #248 (line in Coconut source)
    ) -> Form[T.Any, _coconut_typevar_A_15]:  #249 (line in Coconut source)
    """
    groupedChoice :: (Eq a, Monad m, Monoid v) => [(Text, [(a, v)])] -> Formlet v m a
    -- choices in groups that have names
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(groupedChoiceWith)(_named(groups), default)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupedChoice)  #246 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #263 (line in Coconut source)
def groupedChoice_(  #257 (line in Coconut source)
    groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _Choices[_coconut_typevar_A_16]])],  #258 (line in Coconut source)
    default: Maybe[int]=nothing  #259 (line in Coconut source)
    ) -> Form[T.Any, _coconut_typevar_A_16]:  #260 (line in Coconut source)
    """
    groupedChoice' :: (Monad m, Monoid v) => [(Text, [(a, v)])] -> Maybe Int -> Form v m a
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(groupedChoiceWith_)(_named(groups), default)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupedChoice_)  #257 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def groupedChoiceWith(  #267 (line in Coconut source)
    groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _Named[_coconut_typevar_A_17]])],  #268 (line in Coconut source)
    default: Maybe[_coconut_typevar_A_17]=nothing  #269 (line in Coconut source)
    ) -> Form[T.Any, _coconut_typevar_A_17]:  #270 (line in Coconut source)
    """
    groupedChoiceWith :: (Eq a, Monad m, Monoid v) => [(Text, [(Text, (a, v))])] -> Formlet v m a
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(groupedChoiceWith_)(groups, _position(choicesOf(groups), default))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupedChoiceWith)  #267 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def groupedChoiceWith_(  #277 (line in Coconut source)
    groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _Named[_coconut_typevar_A_18]])],  #278 (line in Coconut source)
    default: Maybe[int]=nothing  #279 (line in Coconut source)
    ) -> Form[T.Any, _coconut_typevar_A_18]:  #280 (line in Coconut source)
    """
    groupedChoiceWith' :: (Monad m, Monoid v) => [(Text, [(Text, (a, v))])] -> Maybe Int -> Form v m a
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(groups, default)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupedChoiceWith_)  #277 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def groupedChoiceMultiple(  #287 (line in Coconut source)
    groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _Choices[_coconut_typevar_A_19]])],  #288 (line in Coconut source)
    default: Maybe[_coconut.typing.Sequence[_coconut_typevar_A_19]]=nothing  #289 (line in Coconut source)
    ) -> Form[T.Any, T.List[_coconut_typevar_A_19]]:  #290 (line in Coconut source)
    """
    groupedChoiceMultiple :: (Eq a, Monad m, Monoid v) => [(Text, [(a, v)])] -> Formlet v m [a]
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(groupedChoiceWithMultiple)(_named(groups), default)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupedChoiceMultiple)  #287 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def groupedChoiceMultiple_(  #297 (line in Coconut source)
    groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _Choices[_coconut_typevar_A_20]])],  #298 (line in Coconut source)
    default: Maybe[_coconut.typing.Sequence[int]]=nothing  #299 (line in Coconut source)
    ) -> Form[T.Any, T.List[_coconut_typevar_A_20]]:  #300 (line in Coconut source)
    """
    groupedChoiceMultiple' :: (Monad m, Monoid v) => [(Text, [(a, v)])] -> Maybe [Int] -> Form v m [a]
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(groupedChoiceWithMultiple_)(_named(groups), default)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupedChoiceMultiple_)  #297 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #307 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def groupedChoiceWithMultiple(  #307 (line in Coconut source)
    groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _Named[_coconut_typevar_A_21]])],  #308 (line in Coconut source)
    default: Maybe[_coconut.typing.Sequence[_coconut_typevar_A_21]]=nothing  #309 (line in Coconut source)
    ) -> Form[T.Any, T.List[_coconut_typevar_A_21]]:  #310 (line in Coconut source)
    """
    groupedChoiceWithMultiple :: (Eq a, Monad m, Monoid v) => [(Text, [(Text, (a, v))])] -> Formlet v m [a]
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(groupedChoiceWithMultiple_)(  #314 (line in Coconut source)
        groups, fmap(_coconut_partial(_positions, choicesOf(groups)), default))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupedChoiceWithMultiple)  #307 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #325 (line in Coconut source)
def groupedChoiceWithMultiple_(  #319 (line in Coconut source)
    groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _Named[_coconut_typevar_A_22]])],  #320 (line in Coconut source)
    default: Maybe[_coconut.typing.Sequence[int]]=nothing  #321 (line in Coconut source)
    ) -> Form[T.Any, T.List[_coconut_typevar_A_22]]:  #322 (line in Coconut source)
    """
    groupedChoiceWithMultiple' :: (Monad m, Monoid v) => [(Text, [(Text, (a, v))])] -> Maybe [Int] -> Form v m [a]
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(_some_of)(groups, maybe([], ident, default))  #326 (line in Coconut source)


# Other fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupedChoiceWithMultiple_)  #319 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def bool_(default: Maybe[bool]=nothing) -> Form[T.Any, bool]:  #332 (line in Coconut source)
    """
    bool :: (Monad m, Monoid v) => Formlet v m Bool
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(_Lone)(Bool(maybe(False, ident, default)))  #336 (line in Coconut source)


#: file :: (Monad m, Monoid v) => Form v m (Maybe FilePath)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(bool_)  #332 (line in Coconut source)


file: Form[T.Any, Maybe[str]] = _Lone(File()).__fmap__(  #340 (line in Coconut source)
    lambda paths: Just(paths[0]) if paths else nothing)  #341 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #340 (line in Coconut source)

#: fileMultiple :: (Monad m, Monoid v) => Form v m [FilePath]
fileMultiple: Form[T.Any, T.List[str]] = _Lone(File())  #345 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #345 (line in Coconut source)


# Validation:


_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #351 (line in Coconut source)
_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #356 (line in Coconut source)
def check(err: _coconut_typevar_V_1, predicate: _coconut.typing.Callable[[_coconut_typevar_A_23], T.Any], form: Form[_coconut_typevar_V_1, _coconut_typevar_A_23]) -> Form[_coconut_typevar_V_1, _coconut_typevar_A_23]:  #351 (line in Coconut source)
    """
    check :: (Monad m, Monoid v) => v -> (a -> Bool) -> Form v m a -> Form v m a
    -- gives the error unless the value is right:
    --  text() |> check$("Can't be empty", bool)
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(validate)(lambda x: Success(x) if predicate(x) else Error(err), form)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #351 (line in Coconut source)


_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #360 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def checkM(err: _coconut_typevar_V_2, predicate: _coconut.typing.Callable[[_coconut_typevar_A_24], T.Any], form: Form[_coconut_typevar_V_2, _coconut_typevar_A_24]) -> Form[_coconut_typevar_V_2, _coconut_typevar_A_24]:  #360 (line in Coconut source)
    """
    checkM :: (Monad m, Monoid v) => v -> (a -> m Bool) -> Form v m a -> Form v m a
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(validateM)(  #364 (line in Coconut source)
        lambda x: fmap(lambda ok: Success(x) if ok else Error(err), predicate(x)), form)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkM)  #360 (line in Coconut source)


_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #369 (line in Coconut source)
_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #369 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #373 (line in Coconut source)
def validate(func: _coconut.typing.Callable[[_coconut_typevar_A_25], Result[_coconut_typevar_V_3, _coconut_typevar_B_0]], form: Form[_coconut_typevar_V_3, _coconut_typevar_A_25]) -> Form[_coconut_typevar_V_3, _coconut_typevar_B_0]:  #369 (line in Coconut source)
    """
    validate :: (Monad m, Monoid v) => (a -> Result v b) -> Form v m a -> Form v m b
    -- check for functions that also change the value, which >=> can join
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(validateM)(_coconut_base_compose(func, (pure, 0, False)), form)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validate)  #369 (line in Coconut source)


_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #377 (line in Coconut source)
_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #377 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #377 (line in Coconut source)

@_coconut_tco  #383 (line in Coconut source)
def validateOptional(  #377 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_26], Result[_coconut_typevar_V_4, _coconut_typevar_B_1]],  #378 (line in Coconut source)
    form: Form[_coconut_typevar_V_4, Maybe[_coconut_typevar_A_26]]  #379 (line in Coconut source)
    ) -> Form[_coconut_typevar_V_4, Maybe[_coconut_typevar_B_1]]:  #380 (line in Coconut source)
    """
    validateOptional :: (Monad m, Monoid v) => (a -> Result v b) -> Form v m (Maybe a) -> Form v m (Maybe b)
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(validate)(  #384 (line in Coconut source)
        lambda x: func(x.x).__fmap__(Just) if (isinstance)(x, Just) else Success(nothing), form)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateOptional)  #377 (line in Coconut source)


_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #389 (line in Coconut source)
_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #389 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def validateM(func: _coconut.typing.Callable[[_coconut_typevar_A_27], T.Any], form: Form[_coconut_typevar_V_5, _coconut_typevar_A_27]) -> Form[_coconut_typevar_V_5, _coconut_typevar_B_2]:  #389 (line in Coconut source)
    """
    validateM :: (Monad m, Monoid v) => (a -> m (Result v b)) -> Form v m a -> Form v m b
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(transform)(func, form)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateM)  #389 (line in Coconut source)


_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #396 (line in Coconut source)
_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #396 (line in Coconut source)

@_coconut_tco  #400 (line in Coconut source)
def conditions(funcs: _coconut.typing.Sequence[(_coconut.typing.Callable[[_coconut_typevar_A_28], Result[_coconut_typevar_V_6, T.Any]])], x: _coconut_typevar_A_28) -> Result[T.List[_coconut_typevar_V_6], _coconut_typevar_A_28]:  #396 (line in Coconut source)
    """
    conditions :: [(a -> Result e b)] -> a -> (Result [e] a)
    -- the errors of all of them, in order, or else x
    """  #400 (line in Coconut source)
    _coconut_where_errs_0 = [r.error for r in map(_coconut_partial((_coconut_pipe), x), funcs) if (isinstance)(r, Error)]  #402 (line in Coconut source)


    if _coconut_where_errs_0:  #401 (line in Coconut source)
        return _coconut_tail_call_of(Error)(_coconut_where_errs_0)  #401 (line in Coconut source)
    return _coconut_tail_call_of(Success)(x)  #401 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(conditions)  #396 (line in Coconut source)


_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #405 (line in Coconut source)
_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #405 (line in Coconut source)

@_coconut_tco  #409 (line in Coconut source)
def disable(form: Form[_coconut_typevar_V_7, _coconut_typevar_A_29]) -> Form[_coconut_typevar_V_7, _coconut_typevar_A_29]:  #405 (line in Coconut source)
    """
    disable :: Form v m a -> Form v m a
    -- notes that it can't be changed, for viewDisabled
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(_Metadata)([Disabled(),], form)  #410 (line in Coconut source)


# Lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disable)  #405 (line in Coconut source)


_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #416 (line in Coconut source)
_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #416 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def listOf(  #416 (line in Coconut source)
    single: Formlet[_coconut_typevar_V_8, _coconut_typevar_A_30],  #417 (line in Coconut source)
    default: Maybe[_coconut.typing.Sequence[_coconut_typevar_A_30]]=nothing  #418 (line in Coconut source)
    ) -> Form[_coconut_typevar_V_8, T.List[_coconut_typevar_A_30]]:  #419 (line in Coconut source)
    """
    listOf :: (Monad m, Monoid v) => (Maybe a -> Form v m b) -> (Maybe [a] -> Form v m [b])
    -- as many of a form as there are; the page says which ones, in a hidden
    --  field called "indices". Without a default, there's one
    """  #424 (line in Coconut source)
    _coconut_where_items_0: T.List[_coconut_typevar_A_30] = maybe([], list, default)  #426 (line in Coconut source)
    _coconut_where_n_0 = 1 if default == nothing else len(_coconut_where_items_0)  #427 (line in Coconut source)
    _coconut_where_indices_0 = ref(  #428 (line in Coconut source)
        indicesRef, text(Just(unparseIndices(range(_coconut_where_n_0)))).__fmap__(parseIndices))  #429 (line in Coconut source)


    # Dates and times:


    return _coconut_tail_call_of(_List)(single(nothing), [single(Just(x)) for x in _coconut_where_items_0], _coconut_where_indices_0)  #425 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #416 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def dateFormlet(fmt: str, default: Maybe[Day]=nothing) -> Form[str, Day]:  #436 (line in Coconut source)
    """
    dateFormlet :: Monad m => String -> Formlet Text m Day
    -- in a format such as "%F"
    """  #440 (line in Coconut source)
    return _coconut_tail_call_of(_time)(Day, fmt, "invalid date", default)  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dateFormlet)  #436 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def timeFormlet(fmt: str, default: Maybe[TimeOfDay]=nothing) -> Form[str, TimeOfDay]:  #444 (line in Coconut source)
    """
    timeFormlet :: Monad m => String -> Formlet Text m TimeOfDay
    -- in a format such as "%H:%M"
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(_time)(TimeOfDay, fmt, "invalid time", default)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeFormlet)  #444 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def localTimeFormlet(  #452 (line in Coconut source)
    dateFormat: str,  #453 (line in Coconut source)
    timeFormat: str,  #454 (line in Coconut source)
    default: Maybe[LocalTime]=nothing  #455 (line in Coconut source)
    ) -> Form[str, LocalTime]:  #456 (line in Coconut source)
    """
    localTimeFormlet :: Monad m => String -> String -> Formlet Text m LocalTime
    -- two fields, "date" and "time"
    """  #460 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(  #461 (line in Coconut source)
        LocalTime, (_coconut_op_U7e_U3e)(  #462 (line in Coconut source)
        "date", dateFormlet(dateFormat, fmap(((lambda _coconut_obj: _coconut_obj.localDay) if TYPE_CHECKING else _coconut.operator.attrgetter("localDay")), default))), (_coconut_op_U7e_U3e)(  #463 (line in Coconut source)
        "time", timeFormlet(timeFormat, fmap(((lambda _coconut_obj: _coconut_obj.localTimeOfDay) if TYPE_CHECKING else _coconut.operator.attrgetter("localTimeOfDay")), default))))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTimeFormlet)  #452 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def utcTimeFormlet(  #468 (line in Coconut source)
    dateFormat: str,  #469 (line in Coconut source)
    timeFormat: str,  #470 (line in Coconut source)
    tz: TimeZone,  #471 (line in Coconut source)
    default: Maybe[UTCTime]=nothing  #472 (line in Coconut source)
    ) -> Form[str, UTCTime]:  #473 (line in Coconut source)
    """
    utcTimeFormlet :: Monad m => String -> String -> TimeZone -> Formlet Text m UTCTime
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(localTimeFormlet(  #477 (line in Coconut source)
        dateFormat, timeFormat, fmap(_coconut_partial(utcToLocalTime, tz), default)  #478 (line in Coconut source)
        ).__fmap__)(_coconut_partial(localTimeToUTC, tz))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcTimeFormlet)  #468 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def optionalDateFormlet(  #482 (line in Coconut source)
    fmt: str,  #483 (line in Coconut source)
    default: Maybe[Day]=nothing  #484 (line in Coconut source)
    ) -> Form[str, Maybe[Day]]:  #485 (line in Coconut source)
    """
    optionalDateFormlet :: Monad m => String -> Maybe Day -> Form Text m (Maybe Day)
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of(_optional_time)(Day, fmt, "invalid date", default)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalDateFormlet)  #482 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def optionalTimeFormlet(  #492 (line in Coconut source)
    fmt: str,  #493 (line in Coconut source)
    default: Maybe[TimeOfDay]=nothing  #494 (line in Coconut source)
    ) -> Form[str, Maybe[TimeOfDay]]:  #495 (line in Coconut source)
    """
    optionalTimeFormlet :: Monad m => String -> Maybe TimeOfDay -> Form Text m (Maybe TimeOfDay)
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(_optional_time)(TimeOfDay, fmt, "invalid time", default)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalTimeFormlet)  #492 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def optionalLocalTimeFormlet(  #502 (line in Coconut source)
    dateFormat: str,  #503 (line in Coconut source)
    timeFormat: str,  #504 (line in Coconut source)
    default: Maybe[LocalTime]=nothing  #505 (line in Coconut source)
    ) -> Form[str, Maybe[LocalTime]]:  #506 (line in Coconut source)
    """
    optionalLocalTimeFormlet :: Monad m => String -> String -> Maybe LocalTime -> Form Text m (Maybe LocalTime)
    -- nothing if either is left empty
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_coconut_partial(liftA2,  #511 (line in Coconut source)
        LocalTime), (_coconut_op_U7e_U3e)(  #512 (line in Coconut source)
        "date", optionalDateFormlet(dateFormat, fmap(((lambda _coconut_obj: _coconut_obj.localDay) if TYPE_CHECKING else _coconut.operator.attrgetter("localDay")), default))), (_coconut_op_U7e_U3e)(  #513 (line in Coconut source)
        "time", optionalTimeFormlet(timeFormat, fmap(((lambda _coconut_obj: _coconut_obj.localTimeOfDay) if TYPE_CHECKING else _coconut.operator.attrgetter("localTimeOfDay")), default))))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalLocalTimeFormlet)  #502 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def optionalUtcTimeFormlet(  #518 (line in Coconut source)
    dateFormat: str,  #519 (line in Coconut source)
    timeFormat: str,  #520 (line in Coconut source)
    tz: TimeZone,  #521 (line in Coconut source)
    default: Maybe[UTCTime]=nothing  #522 (line in Coconut source)
    ) -> Form[str, Maybe[UTCTime]]:  #523 (line in Coconut source)
    """
    optionalUtcTimeFormlet :: Monad m => String -> String -> TimeZone -> Maybe UTCTime -> Form Text m (Maybe UTCTime)
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(optionalLocalTimeFormlet(  #527 (line in Coconut source)
        dateFormat, timeFormat, fmap(_coconut_partial(utcToLocalTime, tz), default)  #528 (line in Coconut source)
        ).__fmap__)(_coconut_partial(fmap, _coconut_partial(localTimeToUTC, tz)))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalUtcTimeFormlet)  #518 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def _time(tp: T.Any, fmt: str, err: str, default: Maybe[T.Any]) -> Form[str, T.Any]:  #532 (line in Coconut source)
    return _coconut_tail_call_of(validate)(_coconut_partial(  #533 (line in Coconut source)
        _parse_time, tp, fmt, err),  #534 (line in Coconut source)
        text(fmap(_coconut_partial(formatTime, defaultTimeLocale, fmt), default)))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_time)  #532 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def _optional_time(  #539 (line in Coconut source)
    tp: T.Any,  #540 (line in Coconut source)
    fmt: str,  #541 (line in Coconut source)
    err: str,  #542 (line in Coconut source)
    default: Maybe[T.Any]  #543 (line in Coconut source)
    ) -> Form[str, T.Any]:  #544 (line in Coconut source)
    return _coconut_tail_call_of(validateOptional)(_coconut_partial(  #545 (line in Coconut source)
        _parse_time, tp, fmt, err),  #546 (line in Coconut source)
        optionalText(fmap(_coconut_partial(formatTime, defaultTimeLocale, fmt), default)))  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional_time)  #539 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def _parse_time(tp: T.Any, fmt: str, err: str, s: str) -> Result[str, T.Any]:  #551 (line in Coconut source)
    _coconut_where_parsed_0 = parseTimeM(tp, True, defaultTimeLocale, fmt, s[:40])  #556 (line in Coconut source)


    if len(s) < 40:  #553 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(Error(err), Success, (asTypeOf)(_coconut_where_parsed_0, nothing))  #552 (line in Coconut source)
    return _coconut_tail_call_of(Error)("Not a valid date/time string")  #554 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_time)  #551 (line in Coconut source)


__all__ = [  #559 (line in Coconut source)
    "Form",  #560 (line in Coconut source)
    "monadic",  #561 (line in Coconut source)
    "ref", "_coconut_op_U7e_U3e",  #562 (line in Coconut source)
    "Formlet",  #564 (line in Coconut source)
    "record",  #565 (line in Coconut source)
    "text",  #566 (line in Coconut source)
    "string",  #567 (line in Coconut source)
    "stringRead",  #568 (line in Coconut source)
    "optionalText",  #569 (line in Coconut source)
    "optionalString",  #570 (line in Coconut source)
    "optionalStringRead",  #571 (line in Coconut source)
    "choice",  #572 (line in Coconut source)
    "choice_",  #573 (line in Coconut source)
    "choiceWith",  #574 (line in Coconut source)
    "choiceWith_",  #575 (line in Coconut source)
    "choiceMultiple",  #576 (line in Coconut source)
    "choiceMultiple_",  #577 (line in Coconut source)
    "choiceWithMultiple",  #578 (line in Coconut source)
    "choiceWithMultiple_",  #579 (line in Coconut source)
    "groupedChoice",  #580 (line in Coconut source)
    "groupedChoice_",  #581 (line in Coconut source)
    "groupedChoiceWith",  #582 (line in Coconut source)
    "groupedChoiceWith_",  #583 (line in Coconut source)
    "groupedChoiceMultiple",  #584 (line in Coconut source)
    "groupedChoiceMultiple_",  #585 (line in Coconut source)
    "groupedChoiceWithMultiple",  #586 (line in Coconut source)
    "groupedChoiceWithMultiple_",  #587 (line in Coconut source)
    "bool_",  #588 (line in Coconut source)
    "file",  #589 (line in Coconut source)
    "fileMultiple",  #590 (line in Coconut source)
    "check",  #591 (line in Coconut source)
    "checkM",  #592 (line in Coconut source)
    "validate",  #593 (line in Coconut source)
    "validateOptional",  #594 (line in Coconut source)
    "validateM",  #595 (line in Coconut source)
    "conditions",  #596 (line in Coconut source)
    "disable",  #597 (line in Coconut source)
    "listOf",  #598 (line in Coconut source)
    "dateFormlet",  #599 (line in Coconut source)
    "timeFormlet",  #600 (line in Coconut source)
    "localTimeFormlet",  #601 (line in Coconut source)
    "utcTimeFormlet",  #602 (line in Coconut source)
    "optionalDateFormlet",  #603 (line in Coconut source)
    "optionalTimeFormlet",  #604 (line in Coconut source)
    "optionalLocalTimeFormlet",  #605 (line in Coconut source)
    "optionalUtcTimeFormlet"]  #606 (line in Coconut source)
