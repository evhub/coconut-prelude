#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4a68a57a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Servant/API/Modifiers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.API.Modifiers: whether an argument has to be there, and whether it has
to be right. The last of each that's given is the one that counts:

    QueryParam_([Required], "page", int)            # an int
    QueryParam_([Required, Lenient], "page", int)   # an Either[str, int]
    QueryParam_([Lenient], "page", int)             # a Maybe[Either[str, int]]
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)


class Modifier():  #15 (line in Coconut source)
    """What can be said of an argument (which can have a Description too)."""  #16 (line in Coconut source)


class Required(Modifier):  #19 (line in Coconut source)
    """
    data Required
    -- if it isn't there, it's an error
    """  #23 (line in Coconut source)


class Optional(Modifier):  #26 (line in Coconut source)
    """
    data Optional
    -- a Maybe
    """  #30 (line in Coconut source)


class Lenient(Modifier):  #33 (line in Coconut source)
    """
    data Lenient
    -- an Either, so that the handler can say what's wrong with it
    """  #37 (line in Coconut source)


class Strict(Modifier):  #40 (line in Coconut source)
    """
    data Strict
    -- if it can't be parsed, it's an error
    """  #44 (line in Coconut source)


if TYPE_CHECKING:  #47 (line in Coconut source)
    Modifiers = _coconut.TypeAliasType("Modifiers", '_coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Modifier], Modifier])]')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    Modifiers = _coconut_type_alias('Modifiers', '_coconut.typing.Sequence[(_coconut.typing.Union[T.Type[Modifier], Modifier])]', _coconut.globals())  #47 (line in Coconut source)



def _last(mods: Modifiers, *options: T.Type[Modifier]) -> T.Type[Modifier]:  #50 (line in Coconut source)
    """Which of the options is given last, or the first of them."""  #51 (line in Coconut source)
    return [options[0], *[option for mod in mods for option in options if mod is option]][-1]  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last)  #50 (line in Coconut source)


def isRequired(mods: Modifiers) -> bool:  #55 (line in Coconut source)
    """
    type family FoldRequired mods :: Bool
    """  #58 (line in Coconut source)
    return _last(mods, Optional, Required) is Required  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRequired)  #55 (line in Coconut source)


def isLenient(mods: Modifiers) -> bool:  #62 (line in Coconut source)
    """
    type family FoldLenient mods :: Bool
    """  #65 (line in Coconut source)
    return _last(mods, Strict, Lenient) is Lenient  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLenient)  #62 (line in Coconut source)


if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def unfoldRequestArgument(mods: Modifiers, found: Maybe[Either[str, T.Any]]) -> Either[_coconut.typing.Optional[str], T.Any]:  #69 (line in Coconut source)
        """
    unfoldRequestArgument :: Monad m => Proxy mods -> m (RequestArgument mods a) -> (Text -> m (RequestArgument mods a)) -> Maybe (Either Text a) -> m (RequestArgument mods a)
    -- here it's Right(argument), or Left(error), which is None for a missing one
    """  #69 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #69 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #69 (line in Coconut source)
                pass  #69 (line in Coconut source)
            elif _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #69 (line in Coconut source)
                _coconut.match_unhandled(found)  #69 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #69 (line in Coconut source)
                    pass  #69 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #69 (line in Coconut source)
            else:  #69 (line in Coconut source)
                _coconut.match_must_be_total(found)  #69 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #75 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_0):  #75 (line in Coconut source)
            return Left(None) if isRequired(mods) else Right(nothing)  #75 (line in Coconut source)
        _coconut_case_item_0 = found  #76 (line in Coconut source)
        if _coconut.bool():  #76 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #76 (line in Coconut source)
            parsed = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #76 (line in Coconut source)
            if isLenient(mods):  #76 (line in Coconut source)
                return Right(  #76 (line in Coconut source)
                    parsed if isRequired(mods) else Just(parsed))  #77 (line in Coconut source)
        if _coconut.isinstance(found, Just) and _coconut.bool():  #79 (line in Coconut source)
            _coconut_case_mods_0 = _coconut_sentinel  #79 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #79 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #79 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_1))[0]  #79 (line in Coconut source)
            return Right(x if isRequired(_coconut_case_mods_0) else Just(x))  #79 (line in Coconut source)
        if _coconut.isinstance(found, Just) and _coconut.bool():  #80 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Left)  #80 (line in Coconut source)
            message = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_2))[0]  #80 (line in Coconut source)
            return Left(message)  #80 (line in Coconut source)


        raise _coconut.NotImplementedError  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('2 mods, found', {"mods": 'Modifiers', "found": 'Maybe[Either[str, T.Any]]', "return": 'Either[_coconut.typing.Optional[str], T.Any]'})  #69 (line in Coconut source)
    def unfoldRequestArgument(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """
    unfoldRequestArgument :: Monad m => Proxy mods -> m (RequestArgument mods a) -> (Text -> m (RequestArgument mods a)) -> Maybe (Either Text a) -> m (RequestArgument mods a)
    -- here it's Right(argument), or Left(error), which is None for a missing one
    """  #69 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #69 (line in Coconut source)
        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("mods" not in _coconut_match_kwargs):  #75 (line in Coconut source)
                _coconut_match_set_name_mods = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #75 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #75 (line in Coconut source)
                        _coconut_match_check_0 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Nothing, 'Nothing', 0, ())  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                mods = _coconut_match_set_name_mods  #75 (line in Coconut source)

                if isRequired(mods):  #75 (line in Coconut source)
                    return _coconut_tail_call_of(Left)(None)  #75 (line in Coconut source)
                return _coconut_tail_call_of(Right)(nothing)  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if not TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #76 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #76 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("mods" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                    _coconut_match_set_name_mods = _coconut_match_args[0]  #76 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #76 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #76 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_parsed = _coconut_match_temp_0[0]  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_0 = True  #76 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #76 (line in Coconut source)
                            _coconut_match_check_0 = None  #76 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    mods = _coconut_match_set_name_mods  #76 (line in Coconut source)
                    parsed = _coconut_match_set_name_parsed  #76 (line in Coconut source)
                    if isLenient(mods):  #76 (line in Coconut source)

                        return _coconut_tail_call_of(Right)(  #76 (line in Coconut source)
                            parsed if isRequired(mods) else Just(parsed))  #77 (line in Coconut source)
                    else:  #76 (line in Coconut source)
                        _coconut_match_check_0 = False  #76 (line in Coconut source)
                        if not TYPE_CHECKING:  #76 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #79 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("mods" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                    _coconut_match_set_name_mods = _coconut_match_args[0]  #79 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #79 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #79 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #79 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #79 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #79 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #79 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #79 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_7[0]  #79 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                        _coconut_match_check_0 = True  #79 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #79 (line in Coconut source)
                                    _coconut_match_check_0 = None  #79 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_6, Right, 'Right', 1, ())  #79 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #79 (line in Coconut source)
                            _coconut_match_check_0 = None  #79 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    mods = _coconut_match_set_name_mods  #79 (line in Coconut source)
                    x = _coconut_match_set_name_x  #79 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(x if isRequired(mods) else Just(x))  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #80 (line in Coconut source)
                if _coconut_match_args_len == 2:  #80 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #80 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #80 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #80 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #80 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[0]  #80 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #80 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                                if _coconut_match_temp_11 is not None:  #80 (line in Coconut source)
                                    _coconut_match_set_name_message = _coconut_match_temp_11[0]  #80 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                        _coconut_match_check_0 = True  #80 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #80 (line in Coconut source)
                                    _coconut_match_check_0 = None  #80 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_10, Left, 'Left', 1, ())  #80 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #80 (line in Coconut source)
                            _coconut_match_check_0 = None  #80 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    message = _coconut_match_set_name_message  #80 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(message)  #80 (line in Coconut source)



        if not _coconut_match_check_0:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unfoldRequestArgument', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #69 (line in Coconut source)




__all__ = [  #83 (line in Coconut source)
    "Modifier",  #84 (line in Coconut source)
    "Required",  #85 (line in Coconut source)
    "Optional",  #86 (line in Coconut source)
    "Lenient",  #87 (line in Coconut source)
    "Strict",  #88 (line in Coconut source)
    "isRequired",  #89 (line in Coconut source)
    "isLenient",  #90 (line in Coconut source)
    "unfoldRequestArgument",  #91 (line in Coconut source)
    "Modifiers"]  #92 (line in Coconut source)
