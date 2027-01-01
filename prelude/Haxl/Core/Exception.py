#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5e27f317

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Haxl/Core/Exception.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Core.Exception: the exceptions of GenHaxl computations.

They come in kinds, which are classes: a TransientError, such as a
FetchError, could go away by itself; a LogicError, such as NotFound, is about
what was asked for; and an InternalError is a mistake, as is a LogicBug, which
is one of Haxl's own. Catching a kind catches all of the exceptions of that
kind, and an exception of your own is a subclass of one of them:

    class RateLimited(TransientError):
        '''The service wants us to slow down.'''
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



import copy as _copy  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)


from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.io import unIO  #18 (line in Coconut source)
from prelude.base.show import show  #19 (line in Coconut source)
from prelude.base.show import showParen  #19 (line in Coconut source)
from prelude.base.show import showString  #19 (line in Coconut source)
from prelude.base.show import shows  #19 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)


class HaxlException(Exception):  #23 (line in Coconut source)
    """
    data HaxlException = forall e. MiddleException e => HaxlException (Maybe Stack) e
    -- the base class of Haxl's exceptions. labels is the labels (withLabel)
    --  that it was thrown under, outermost first, if ReportExceptionLabelStack is set
    """  #28 (line in Coconut source)
    labels: Maybe[_coconut.typing.Sequence[str]] = nothing  #29 (line in Coconut source)

    @property  #31 (line in Coconut source)
    def message(self) -> str:  #32 (line in Coconut source)
        return "" if not self.args else str(self.args[0])  #32 (line in Coconut source)


    def withLabels(self, labels: _coconut.typing.Sequence[str]) -> T.Self:  #34 (line in Coconut source)
        """The same exception, as thrown under some labels, unless it knows what they were already."""  #35 (line in Coconut source)
        if (isinstance)(self.labels, Just):  #36 (line in Coconut source)
            return self  #37 (line in Coconut source)
        labelled = _copy.copy(self)  #38 (line in Coconut source)
        labelled.labels = Just(labels)  # NOQA (it's a new exception)  #39 (line in Coconut source)
        return labelled  #40 (line in Coconut source)


    def __str__(self) -> str:  #42 (line in Coconut source)
        return "\n".join([self.message, *_stackLines(self.labels)])  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #44 (line in Coconut source)
            d > 10,  #45 (line in Coconut source)
            _coconut_base_compose(shows(self.message), (showString(type(self).__name__ + " "), 0, False)))  #46 (line in Coconut source)


    def __toJSON__(self) -> T.Any:  #49 (line in Coconut source)
        return dict(_stackField(self.labels)) | {  #49 (line in Coconut source)
            "type": _kindOf(type(self).__mro__),  #50 (line in Coconut source)
            "name": type(self).__name__,  #51 (line in Coconut source)
            "txt": show(self)}  #52 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  # type: ignore  #55 (line in Coconut source)
        return (type(self) is type(other) and self.args == other.args)  # type: ignore  #55 (line in Coconut source)


    def __hash__(self) -> int:  #59 (line in Coconut source)
        return hash((type(self), self.args))  #59 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #59 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)

def _kindOf(mro: _coconut.typing.Iterable[type]) -> str:  #62 (line in Coconut source)
    """The kind of exception that a class is: the base class of it that's right below HaxlException."""  #63 (line in Coconut source)
    return next(  #64 (line in Coconut source)
        (cls.__name__ for cls in mro if HaxlException in cls.__bases__),  #65 (line in Coconut source)
        HaxlException.__name__)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kindOf)  #62 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    def _stackLines(labels: Maybe[_coconut.typing.Sequence[str]]) -> _coconut.typing.Sequence[str]:  #70 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #70 (line in Coconut source)
            if _coconut.isinstance(labels, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(labels, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #70 (line in Coconut source)
                pass  #70 (line in Coconut source)
            else:  #70 (line in Coconut source)
                _coconut.match_must_be_total(labels)  #70 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        if _coconut.isinstance(labels, Just):  #72 (line in Coconut source)
            _coconut_case_labels_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(labels))[0]  #72 (line in Coconut source)
            return ["  " + label for label in _coconut_case_labels_0]  #72 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #73 (line in Coconut source)
        if _coconut.is_instance(labels, _coconut_case_instance_0):  #73 (line in Coconut source)
            return []  #73 (line in Coconut source)


        raise _coconut.NotImplementedError  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_match_params('1 labels', {"labels": 'Maybe[_coconut.typing.Sequence[str]]', "return": '_coconut.typing.Sequence[str]'})  #70 (line in Coconut source)
    def _stackLines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #72 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_labels = _coconut_match_temp_1[0]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #72 (line in Coconut source)
                        _coconut_match_check_0 = None  #72 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #72 (line in Coconut source)

                return ["  " + label for label in labels]  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #73 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #73 (line in Coconut source)
                        _coconut_match_check_0 = None  #73 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)

                return []  #73 (line in Coconut source)



        if not _coconut_match_check_0:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stackLines', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #70 (line in Coconut source)




if TYPE_CHECKING:  #76 (line in Coconut source)
    def _stackField(labels: Maybe[_coconut.typing.Sequence[str]]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]:  #76 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #76 (line in Coconut source)
            if _coconut.isinstance(labels, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(labels, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #76 (line in Coconut source)
                pass  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                _coconut.match_must_be_total(labels)  #76 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        if _coconut.isinstance(labels, Just):  #78 (line in Coconut source)
            _coconut_case_labels_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(labels))[0]  #78 (line in Coconut source)
            return [("stack", list(_coconut_case_labels_1)),]  #78 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        if _coconut.is_instance(labels, _coconut_case_instance_1):  #79 (line in Coconut source)
            return []  #79 (line in Coconut source)


        raise _coconut.NotImplementedError  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    @_coconut_match_params('1 labels', {"labels": 'Maybe[_coconut.typing.Sequence[str]]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]'})  #76 (line in Coconut source)
    def _stackField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_1:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #78 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_labels = _coconut_match_temp_5[0]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_1 = True  #78 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #78 (line in Coconut source)
                        _coconut_match_check_1 = None  #78 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #78 (line in Coconut source)

                return [("stack", list(labels)),]  #78 (line in Coconut source)

        if not _coconut_match_check_1:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #79 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_1 = True  #79 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #79 (line in Coconut source)
                        _coconut_match_check_1 = None  #79 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)

                return []  #79 (line in Coconut source)



        if not _coconut_match_check_1:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stackField', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #76 (line in Coconut source)




class TransientError(HaxlException):  #82 (line in Coconut source)
    """For failures that may go away: of the network, or of a service."""  #83 (line in Coconut source)


class LogicError(HaxlException):  #86 (line in Coconut source)
    """For what was asked for being impossible: no result, or a bad one."""  #87 (line in Coconut source)


class InternalError(HaxlException):  #90 (line in Coconut source)
    """For mistakes in how Haxl is used, which should usually be found by whoever runs it."""  #91 (line in Coconut source)


class LogicBug(HaxlException):  #94 (line in Coconut source)
    """For mistakes in Haxl itself, or in data sources."""  #95 (line in Coconut source)


class CriticalError(InternalError):  #98 (line in Coconut source)
    """Something that should never happen."""  #99 (line in Coconut source)


class NonHaxlException(InternalError):  #102 (line in Coconut source)
    """Some other exception, as a HaxlException (asHaxlException)."""  #103 (line in Coconut source)


class DataSourceError(InternalError):  #106 (line in Coconut source)
    """Something wrong with a data source, such as it not having been set up."""  #107 (line in Coconut source)


class NotFound(LogicError):  #110 (line in Coconut source)
    """Generic "not found" exception."""  #111 (line in Coconut source)


class UnexpectedType(LogicError):  #114 (line in Coconut source)
    """Generic "unexpected type" exception."""  #115 (line in Coconut source)


class EmptyList(LogicError):  #118 (line in Coconut source)
    """Generic "input list was empty" exception."""  #119 (line in Coconut source)


class JSONError(LogicError):  #122 (line in Coconut source)
    """Generic "incorrect assumptions about JSON data" exception."""  #123 (line in Coconut source)


class InvalidParameter(LogicError):  #126 (line in Coconut source)
    """Generic "passing some invalid parameter" exception."""  #127 (line in Coconut source)


class MonadFail(LogicError):  #130 (line in Coconut source)
    """What fail throws."""  #131 (line in Coconut source)


class FetchError(TransientError):  #134 (line in Coconut source)
    """Generic transient fetching exceptions."""  #135 (line in Coconut source)


def asHaxlException(exc: BaseException) -> HaxlException:  #138 (line in Coconut source)
    """
    asHaxlException :: SomeException -> HaxlException
    """  #141 (line in Coconut source)
    return exc if (_coconut.isinstance)(exc, HaxlException) else NonHaxlException(show(exc))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asHaxlException)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def rethrowAsyncExceptions(exc: BaseException) -> IO[Unit]:  #145 (line in Coconut source)
    """
    rethrowAsyncExceptions :: SomeException -> IO ()
    -- for handlers of everything, which shouldn't stop what's meant to stop a thread
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _rethrow(exc))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rethrowAsyncExceptions)  #145 (line in Coconut source)


def _rethrow(exc: BaseException) -> Unit:  #153 (line in Coconut source)
    if not (_coconut.isinstance)(exc, Exception):  #154 (line in Coconut source)
        raise exc  #155 (line in Coconut source)
    return ()  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rethrow)  #153 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def _attempted(io: IO[_coconut_typevar_A_0]) -> Either[BaseException, _coconut_typevar_A_0]:  #159 (line in Coconut source)
    try:  #160 (line in Coconut source)
        return Right(unIO(io))  #161 (line in Coconut source)
    except Exception as exc:  #162 (line in Coconut source)
        return _coconut_tail_call_of(Left)(exc)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempted)  #159 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def tryWithRethrow(io: IO[_coconut_typevar_A_1]) -> IO[Either[BaseException, _coconut_typevar_A_1]]:  #166 (line in Coconut source)
    """
    tryWithRethrow :: IO a -> IO (Either SomeException a)
    -- (asynchronous exceptions aren't caught)
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _attempted(io))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWithRethrow)  #166 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "HaxlException",  #175 (line in Coconut source)
    "TransientError",  #176 (line in Coconut source)
    "LogicError",  #177 (line in Coconut source)
    "InternalError",  #178 (line in Coconut source)
    "LogicBug",  #179 (line in Coconut source)
    "CriticalError",  #180 (line in Coconut source)
    "NonHaxlException",  #181 (line in Coconut source)
    "DataSourceError",  #182 (line in Coconut source)
    "NotFound",  #183 (line in Coconut source)
    "UnexpectedType",  #184 (line in Coconut source)
    "EmptyList",  #185 (line in Coconut source)
    "JSONError",  #186 (line in Coconut source)
    "InvalidParameter",  #187 (line in Coconut source)
    "MonadFail",  #188 (line in Coconut source)
    "FetchError",  #189 (line in Coconut source)
    "asHaxlException",  #190 (line in Coconut source)
    "rethrowAsyncExceptions",  #191 (line in Coconut source)
    "tryWithRethrow"]  #192 (line in Coconut source)
