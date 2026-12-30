#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc4bd92b4

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../prelude-source/Data/Yaml/Builder.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Yaml.Builder (the yaml package): writing YAML with anchors, aliases, and
keys that aren't strings, which a Value can't have:

    import prelude.Data.Yaml.Builder as B

    B.toByteString(B.mapping([
        ("base", B.namedMapping("base", [("retries", B.toYaml(3))])),
        ("other", B.alias("base")),
    ]))
    # b"base: &base\\n  retries: 3\\nother: *base\\n"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.show import show  #18 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Data.Aeson import Number  #21 (line in Coconut source)
from prelude.Data.Aeson import _written  #21 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #22 (line in Coconut source)
from prelude.Data.Yaml.Internal import defaultStringStyle  #23 (line in Coconut source)
from prelude.Data.Yaml.Internal import stringScalar  #23 (line in Coconut source)
from prelude.Text.Libyaml import FormatOptions  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Text.Libyaml import _write_file  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Text.Libyaml import defaultFormatOptions  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Text.Libyaml import setWidth  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Text.Libyaml.Emitter import emit  #25 (line in Coconut source)
from prelude.Text.Libyaml.Types import Anchor  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import AnyMapping  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import AnySequence  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import Event  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventAlias  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventDocumentEnd  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventDocumentStart  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventMappingEnd  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventMappingStart  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventScalar  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventSequenceEnd  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventSequenceStart  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventStreamEnd  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventStreamStart  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import NoTag  #26 (line in Coconut source)
from prelude.Text.Libyaml.Types import PlainNoTag  #26 (line in Coconut source)


class YamlBuilder(_coconut.NamedTuple("YamlBuilder", [("events", 'T.Tuple[Event, ...]')])):  #46 (line in Coconut source)
    """
    newtype YamlBuilder = YamlBuilder { unYamlBuilder :: [Event] -> [Event] }
    -- a node of a document: its events
    """  #50 (line in Coconut source)

    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('events',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        events: T.Tuple[Event, ...]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (events,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

    def unYamlBuilder(self, rest: _coconut.typing.Sequence[Event]) -> T.List[Event]:  #52 (line in Coconut source)
        """The events, before some others."""  #53 (line in Coconut source)
        return [*self.events, *rest]  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('events',))  #54 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def toYaml(x: T.Any) -> YamlBuilder:  #57 (line in Coconut source)
        """
    toYaml :: ToYaml a => a -> YamlBuilder
    -- a node for a str, a number, a bool, None or a Maybe, a list of these, a
    --  mapping, or a list of pairs of a key and a value; or for whatever
    --  defines __toYaml__
    """  #57 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        if _coconut.isinstance(x, YamlBuilder):  #65 (line in Coconut source)
            _coconut_case_x_0 = x  #65 (line in Coconut source)
            return _coconut_case_x_0  #65 (line in Coconut source)
        _coconut_case_x_1 = x  #66 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__toYaml__"):  #66 (line in Coconut source)
            return method(_coconut_case_x_1, "__toYaml__")()  #66 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #67 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #67 (line in Coconut source)
            return toYaml(_coconut_case_x_2)  #67 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #68 (line in Coconut source)
        if _coconut_case_x_3 is None or (isinstance)(_coconut_case_x_3, Nothing):  #68 (line in Coconut source)
            return null  #68 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #69 (line in Coconut source)
        if _coconut_case_x_4 is True or _coconut_case_x_4 is False:  #69 (line in Coconut source)
            return bool(_coconut_case_x_4)  #69 (line in Coconut source)
        if _coconut.isinstance(x, str):  #70 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #70 (line in Coconut source)
            return string(_coconut_case_x_5)  #70 (line in Coconut source)
        _coconut_case_item_0 = x  #71 (line in Coconut source)
        if _coconut.bool():  #71 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #71 (line in Coconut source)
            return scientific(_coconut_case_x_6)  #71 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #72 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #72 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #72 (line in Coconut source)
            return mappingComplex(  #72 (line in Coconut source)
                [(toYaml(k), toYaml(v)) for k, v in _coconut_case_x_7.items()])  #73 (line in Coconut source)
        _coconut_case_item_1 = x  #75 (line in Coconut source)
        if _coconut.bool():  #77 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_case_x_8 and all((_is_plain_tuple(p) and len(p) == 2 for p in _coconut_case_x_8)):  #77 (line in Coconut source)
                return mappingComplex([(toYaml(k), toYaml(v)) for k, v in _coconut_case_x_8])  #79 (line in Coconut source)
        _coconut_case_item_2 = x  #80 (line in Coconut source)
        if _coconut.bool():  #80 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #80 (line in Coconut source)
            return array([toYaml(y) for y in _coconut_case_x_9])  #80 (line in Coconut source)
        _coconut_case_x_10 = _coconut_sentinel  #81 (line in Coconut source)
        raise TypeError(f"no instance ToYaml {type(_coconut_case_x_10).__name__}: {show(_coconut_case_x_10)}")  #82 (line in Coconut source)


else:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'YamlBuilder'})  #57 (line in Coconut source)
    def toYaml(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """
    toYaml :: ToYaml a => a -> YamlBuilder
    -- a node for a str, a number, a bool, None or a Maybe, a list of these, a
    --  mapping, or a list of pairs of a key and a value; or for whatever
    --  defines __toYaml__
    """  #57 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #57 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #57 (line in Coconut source)
        while True:  #57 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #57 (line in Coconut source)
            if not _coconut_match_check_0:  #65 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #65 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, YamlBuilder):  #65 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)
                    x = _coconut_match_set_name_x  #65 (line in Coconut source)

                    return x  #65 (line in Coconut source)

            if not _coconut_match_check_0:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #66 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #66 (line in Coconut source)
                    if not _coconut_match_kwargs:  #66 (line in Coconut source)
                        _coconut_match_check_0 = True  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    x = _coconut_match_set_name_x  #66 (line in Coconut source)
                    if (defines)(x, "__toYaml__"):  #66 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toYaml__"))()  #66 (line in Coconut source)
                    else:  #66 (line in Coconut source)
                        _coconut_match_check_0 = False  #66 (line in Coconut source)

            if not _coconut_match_check_0:  #67 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
                if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #67 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Just):  #67 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #67 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #67 (line in Coconut source)
                            if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                _coconut_match_check_0 = True  #67 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #67 (line in Coconut source)
                            _coconut_match_check_0 = None  #67 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    x = _coconut_match_set_name_x  #67 (line in Coconut source)

                    try:  #67 (line in Coconut source)
                        _coconut_tre_check_0 = toYaml is _coconut_recursive_func_0  #67 (line in Coconut source)
                    except _coconut.NameError:  #67 (line in Coconut source)
                        _coconut_tre_check_0 = False  #67 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #67 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #67 (line in Coconut source)
                        continue  #67 (line in Coconut source)
                    else:  #67 (line in Coconut source)
                        return _coconut_tail_call_of(toYaml)(x)  #67 (line in Coconut source)


            if not _coconut_match_check_0:  #68 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #68 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_0 = True  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    x = _coconut_match_set_name_x  #68 (line in Coconut source)
                    if x is None or (isinstance)(x, Nothing):  #68 (line in Coconut source)

                        return null  #68 (line in Coconut source)
                    else:  #68 (line in Coconut source)
                        _coconut_match_check_0 = False  #68 (line in Coconut source)

            if not _coconut_match_check_0:  #69 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #69 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #69 (line in Coconut source)
                    if not _coconut_match_kwargs:  #69 (line in Coconut source)
                        _coconut_match_check_0 = True  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    x = _coconut_match_set_name_x  #69 (line in Coconut source)
                    if x is True or x is False:  #69 (line in Coconut source)

                        return _coconut_tail_call_of(bool)(x)  #69 (line in Coconut source)
                    else:  #69 (line in Coconut source)
                        _coconut_match_check_0 = False  #69 (line in Coconut source)

            if not _coconut_match_check_0:  #70 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, str):  #70 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    x = _coconut_match_set_name_x  #70 (line in Coconut source)

                    return _coconut_tail_call_of(string)(x)  #70 (line in Coconut source)

            if not _coconut_match_check_0:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, (int, float, Scientific)):  #71 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  #71 (line in Coconut source)

                    return _coconut_tail_call_of(scientific)(x)  #71 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, T.Mapping):  #72 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    x = _coconut_match_set_name_x  #72 (line in Coconut source)

                    return _coconut_tail_call_of(mappingComplex)(  #72 (line in Coconut source)
                        [(toYaml(k), toYaml(v)) for k, v in x.items()])  #73 (line in Coconut source)

            if not _coconut_match_check_0:  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #75 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, (list, tuple)):  #75 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                if _coconut_match_check_0:  #75 (line in Coconut source)
                    x = _coconut_match_set_name_x  #75 (line in Coconut source)
                    if x and all((_is_plain_tuple(p) and len(p) == 2 for p in x)):  #77 (line in Coconut source)

                        return _coconut_tail_call_of(mappingComplex)([(toYaml(k), toYaml(v)) for k, v in x])  #79 (line in Coconut source)
                    else:  #77 (line in Coconut source)
                        _coconut_match_check_0 = False  #75 (line in Coconut source)

            if not _coconut_match_check_0:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #80 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, (list, tuple)):  #80 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    x = _coconut_match_set_name_x  #80 (line in Coconut source)

                    return _coconut_tail_call_of(array)([toYaml(y) for y in x])  #80 (line in Coconut source)

            if not _coconut_match_check_0:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #81 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    x = _coconut_match_set_name_x  #81 (line in Coconut source)

                    raise TypeError(f"no instance ToYaml {type(x).__name__}: {show(x)}")  #82 (line in Coconut source)



            if not _coconut_match_check_0:  #57 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toYaml', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #57 (line in Coconut source)
            return None  #57 (line in Coconut source)

    _coconut_recursive_func_0 = toYaml  #57 (line in Coconut source)



def pair(key: str, x: T.Any) -> (_coconut.typing.Tuple[str, YamlBuilder]):  #85 (line in Coconut source)
    """
    (.=) :: ToYaml a => Text -> a -> (Text, YamlBuilder)
    """  #88 (line in Coconut source)
    return (key, toYaml(x))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #85 (line in Coconut source)


def maybeNamedMappingComplex(  #92 (line in Coconut source)
    anchor: Anchor,  #93 (line in Coconut source)
    pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[YamlBuilder, YamlBuilder])]  #94 (line in Coconut source)
    ) -> YamlBuilder:  #95 (line in Coconut source)
    """
    maybeNamedMappingComplex :: Maybe Text -> [(YamlBuilder, YamlBuilder)] -> YamlBuilder
    """  #98 (line in Coconut source)
    return YamlBuilder((  #99 (line in Coconut source)
        EventMappingStart(NoTag(), AnyMapping(), anchor),  #100 (line in Coconut source)
        *(event for key, value in pairs for event in key.events + value.events),  #101 (line in Coconut source)
        EventMappingEnd()))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedMappingComplex)  #92 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def mappingComplex(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[YamlBuilder, YamlBuilder])]) -> YamlBuilder:  #106 (line in Coconut source)
    """
    mappingComplex :: [(YamlBuilder, YamlBuilder)] -> YamlBuilder
    -- a mapping with any nodes as its keys
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedMappingComplex)(nothing, pairs)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mappingComplex)  #106 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def namedMappingComplex(name: str, pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[YamlBuilder, YamlBuilder])]) -> YamlBuilder:  #114 (line in Coconut source)
    """
    namedMappingComplex :: Text -> [(YamlBuilder, YamlBuilder)] -> YamlBuilder
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedMappingComplex)(Just(name), pairs)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedMappingComplex)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def maybeNamedMapping(anchor: Anchor, pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, YamlBuilder])]) -> YamlBuilder:  #121 (line in Coconut source)
    """
    maybeNamedMapping :: Maybe Text -> [(Text, YamlBuilder)] -> YamlBuilder
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedMappingComplex)(anchor, [(string(key), value) for key, value in pairs])  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedMapping)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def mapping(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, YamlBuilder])]) -> YamlBuilder:  #128 (line in Coconut source)
    """
    mapping :: [(Text, YamlBuilder)] -> YamlBuilder
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedMapping)(nothing, pairs)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapping)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def namedMapping(name: str, pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, YamlBuilder])]) -> YamlBuilder:  #135 (line in Coconut source)
    """
    namedMapping :: Text -> [(Text, YamlBuilder)] -> YamlBuilder
    -- with an anchor, for an alias
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedMapping)(Just(name), pairs)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedMapping)  #135 (line in Coconut source)


def maybeNamedArray(anchor: Anchor, items: _coconut.typing.Sequence[YamlBuilder]) -> YamlBuilder:  #143 (line in Coconut source)
    """
    maybeNamedArray :: Maybe Text -> [YamlBuilder] -> YamlBuilder
    """  #146 (line in Coconut source)
    return YamlBuilder((  #147 (line in Coconut source)
        EventSequenceStart(NoTag(), AnySequence(), anchor),  #148 (line in Coconut source)
        *(event for item in items for event in item.events),  #149 (line in Coconut source)
        EventSequenceEnd()))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedArray)  #143 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def array(items: _coconut.typing.Sequence[YamlBuilder]) -> YamlBuilder:  #154 (line in Coconut source)
    """
    array :: [YamlBuilder] -> YamlBuilder
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedArray)(nothing, items)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(array)  #154 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def namedArray(name: str, items: _coconut.typing.Sequence[YamlBuilder]) -> YamlBuilder:  #161 (line in Coconut source)
    """
    namedArray :: Text -> [YamlBuilder] -> YamlBuilder
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedArray)(Just(name), items)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedArray)  #161 (line in Coconut source)


def maybeNamedString(anchor: Anchor, text: str) -> YamlBuilder:  #168 (line in Coconut source)
    """
    maybeNamedString :: Maybe Text -> Text -> YamlBuilder
    """  #171 (line in Coconut source)
    return YamlBuilder((stringScalar(defaultStringStyle, anchor, text),))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedString)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def string(text: str) -> YamlBuilder:  #175 (line in Coconut source)
    """
    string :: Text -> YamlBuilder
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedString)(nothing, text)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def namedString(name: str, text: str) -> YamlBuilder:  #182 (line in Coconut source)
    """
    namedString :: Text -> Text -> YamlBuilder
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedString)(Just(name), text)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedString)  #182 (line in Coconut source)


def _plain(anchor: Maybe[str], text: str) -> YamlBuilder:  #189 (line in Coconut source)
    return YamlBuilder((EventScalar(text, NoTag(), PlainNoTag(), anchor),))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #189 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def maybeNamedScientific(anchor: Anchor, n: _coconut.typing.Union[int, float, Scientific]) -> YamlBuilder:  #193 (line in Coconut source)
    """
    maybeNamedScientific :: Maybe Text -> Scientific -> YamlBuilder
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(anchor, _written(None, "", Number(n)))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedScientific)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def scientific(n: _coconut.typing.Union[int, float, Scientific]) -> YamlBuilder:  #200 (line in Coconut source)
    """
    scientific :: Scientific -> YamlBuilder
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedScientific)(nothing, n)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scientific)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def namedScientific(name: str, n: _coconut.typing.Union[int, float, Scientific]) -> YamlBuilder:  #207 (line in Coconut source)
    """
    namedScientific :: Text -> Scientific -> YamlBuilder
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedScientific)(Just(name), n)  #211 (line in Coconut source)


#: number :: Scientific -> YamlBuilder
#: -- deprecated in Haskell, for scientific
if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedScientific)  #207 (line in Coconut source)


number = scientific  #216 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def maybeNamedBool(anchor: Anchor, b: T.Any) -> YamlBuilder:  #219 (line in Coconut source)
    """
    maybeNamedBool :: Maybe Text -> Bool -> YamlBuilder
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(anchor, "true" if b else "false")  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedBool)  #219 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def bool(b: T.Any) -> YamlBuilder:  #226 (line in Coconut source)
    """
    bool :: Bool -> YamlBuilder
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedBool)(nothing, b)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bool)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def namedBool(name: str, b: T.Any) -> YamlBuilder:  #233 (line in Coconut source)
    """
    namedBool :: Text -> Bool -> YamlBuilder
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedBool)(Just(name), b)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedBool)  #233 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def maybeNamedNull(anchor: Anchor) -> YamlBuilder:  #240 (line in Coconut source)
    """
    maybeNamedNull :: Maybe Text -> YamlBuilder
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(anchor, "null")  #244 (line in Coconut source)


#: null :: YamlBuilder
if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedNull)  #240 (line in Coconut source)


null: YamlBuilder = maybeNamedNull(nothing)  #248 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #248 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def namedNull(name: str) -> YamlBuilder:  #251 (line in Coconut source)
    """
    namedNull :: Text -> YamlBuilder
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedNull)(Just(name))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedNull)  #251 (line in Coconut source)


def alias(name: str) -> YamlBuilder:  #258 (line in Coconut source)
    """
    alias :: Text -> YamlBuilder
    -- the node with this name again
    """  #262 (line in Coconut source)
    return YamlBuilder((EventAlias(name),))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alias)  #258 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def toByteStringWith(options: FormatOptions, x: T.Any) -> bytes:  #266 (line in Coconut source)
    """
    toByteStringWith :: ToYaml a => FormatOptions -> a -> ByteString
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(emit(  #270 (line in Coconut source)
        options, [  #271 (line in Coconut source)
            EventStreamStart(),  #273 (line in Coconut source)
            EventDocumentStart(),  #274 (line in Coconut source)
            *toYaml(x).events,  #275 (line in Coconut source)
            EventDocumentEnd(),  #276 (line in Coconut source)
            EventStreamEnd()]  #277 (line in Coconut source)
        ).encode)()  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toByteStringWith)  #266 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def toByteString(x: T.Any) -> bytes:  #282 (line in Coconut source)
    """
    toByteString :: ToYaml a => a -> ByteString
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(toByteStringWith)(defaultFormatOptions, x)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toByteString)  #282 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def writeYamlFileWith(options: FormatOptions, path: str, x: T.Any) -> IO[Unit]:  #289 (line in Coconut source)
    """
    writeYamlFileWith :: ToYaml a => FormatOptions -> FilePath -> a -> IO ()
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_write_file)(path, toByteStringWith(options, x))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeYamlFileWith)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def writeYamlFile(path: str, x: T.Any) -> IO[Unit]:  #296 (line in Coconut source)
    """
    writeYamlFile :: ToYaml a => FilePath -> a -> IO ()
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(writeYamlFileWith)(defaultFormatOptions, path, x)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeYamlFile)  #296 (line in Coconut source)


__all__ = [  #303 (line in Coconut source)
    "setWidth",  #304 (line in Coconut source)
    "FormatOptions",  #305 (line in Coconut source)
    "YamlBuilder",  #306 (line in Coconut source)
    "toYaml",  #307 (line in Coconut source)
    "pair",  #308 (line in Coconut source)
    "maybeNamedMappingComplex",  #309 (line in Coconut source)
    "mappingComplex",  #310 (line in Coconut source)
    "namedMappingComplex",  #311 (line in Coconut source)
    "maybeNamedMapping",  #312 (line in Coconut source)
    "mapping",  #313 (line in Coconut source)
    "namedMapping",  #314 (line in Coconut source)
    "maybeNamedArray",  #315 (line in Coconut source)
    "array",  #316 (line in Coconut source)
    "namedArray",  #317 (line in Coconut source)
    "maybeNamedString",  #318 (line in Coconut source)
    "string",  #319 (line in Coconut source)
    "namedString",  #320 (line in Coconut source)
    "maybeNamedScientific",  #321 (line in Coconut source)
    "scientific",  #322 (line in Coconut source)
    "namedScientific",  #323 (line in Coconut source)
    "number",  #324 (line in Coconut source)
    "maybeNamedBool",  #325 (line in Coconut source)
    "bool",  #326 (line in Coconut source)
    "namedBool",  #327 (line in Coconut source)
    "maybeNamedNull",  #328 (line in Coconut source)
    "null",  #329 (line in Coconut source)
    "namedNull",  #330 (line in Coconut source)
    "alias",  #331 (line in Coconut source)
    "toByteStringWith",  #332 (line in Coconut source)
    "toByteString",  #333 (line in Coconut source)
    "writeYamlFileWith",  #334 (line in Coconut source)
    "writeYamlFile"]  #335 (line in Coconut source)
