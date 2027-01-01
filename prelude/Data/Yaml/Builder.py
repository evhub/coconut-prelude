#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5824c9ed

# Compiled with Coconut version 3.4.0-post_dev137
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
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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
from prelude.Text.Libyaml import FormatOptions  #24 (line in Coconut source)
from prelude.Text.Libyaml import _write_file  #24 (line in Coconut source)
from prelude.Text.Libyaml import defaultFormatOptions  #24 (line in Coconut source)
from prelude.Text.Libyaml import setWidth  #24 (line in Coconut source)
from prelude.Text.Libyaml.Emitter import emit  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import Anchor  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import AnyMapping  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import AnySequence  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import Event  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventAlias  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventDocumentEnd  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventDocumentStart  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventMappingEnd  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventMappingStart  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventScalar  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventSequenceEnd  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventSequenceStart  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventStreamEnd  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventStreamStart  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import NoTag  #31 (line in Coconut source)
from prelude.Text.Libyaml.Types import PlainNoTag  #31 (line in Coconut source)


class YamlBuilder(_coconut.NamedTuple("YamlBuilder", [("events", 'T.Tuple[Event, ...]')])):  #51 (line in Coconut source)
    """
    newtype YamlBuilder = YamlBuilder { unYamlBuilder :: [Event] -> [Event] }
    -- a node of a document: its events
    """  #55 (line in Coconut source)

    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('events',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        events: T.Tuple[Event, ...]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (events,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    def unYamlBuilder(self, rest: _coconut.typing.Sequence[Event]) -> T.List[Event]:  #57 (line in Coconut source)
        """The events, before some others."""  #58 (line in Coconut source)
        return [*self.events, *rest]  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('events',))  #59 (line in Coconut source)

if TYPE_CHECKING:  #62 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def toYaml(x: T.Any) -> YamlBuilder:  #62 (line in Coconut source)
        """
    toYaml :: ToYaml a => a -> YamlBuilder
    -- a node for a str, a number, a bool, None or a Maybe, a list of these, a
    --  mapping, or a list of pairs of a key and a value; or for whatever
    --  defines __toYaml__
    """  #62 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        if _coconut.isinstance(x, YamlBuilder):  #70 (line in Coconut source)
            _coconut_case_x_0 = x  #70 (line in Coconut source)
            return _coconut_case_x_0  #70 (line in Coconut source)
        _coconut_case_x_1 = x  #71 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__toYaml__"):  #71 (line in Coconut source)
            return method(_coconut_case_x_1, "__toYaml__")()  #71 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #72 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #72 (line in Coconut source)
            return toYaml(_coconut_case_x_2)  #72 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #73 (line in Coconut source)
        if _coconut_case_x_3 is None or (isinstance)(_coconut_case_x_3, Nothing):  #73 (line in Coconut source)
            return null  #73 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #74 (line in Coconut source)
        if _coconut_case_x_4 is True or _coconut_case_x_4 is False:  #74 (line in Coconut source)
            return bool(_coconut_case_x_4)  #74 (line in Coconut source)
        if _coconut.isinstance(x, str):  #75 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #75 (line in Coconut source)
            return string(_coconut_case_x_5)  #75 (line in Coconut source)
        _coconut_case_item_0 = x  #76 (line in Coconut source)
        if _coconut.bool():  #76 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #76 (line in Coconut source)
            return scientific(_coconut_case_x_6)  #76 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #77 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #77 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #77 (line in Coconut source)
            return mappingComplex(  #77 (line in Coconut source)
                [(toYaml(k), toYaml(v)) for k, v in _coconut_case_x_7.items()])  #78 (line in Coconut source)
        _coconut_case_item_1 = x  #80 (line in Coconut source)
        if _coconut.bool():  #82 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #80 (line in Coconut source)
            if _coconut_case_x_8 and all((_is_plain_tuple(p) and len(p) == 2 for p in _coconut_case_x_8)):  #82 (line in Coconut source)
                return mappingComplex([(toYaml(k), toYaml(v)) for k, v in _coconut_case_x_8])  #84 (line in Coconut source)
        _coconut_case_item_2 = x  #85 (line in Coconut source)
        if _coconut.bool():  #85 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #85 (line in Coconut source)
            return array([toYaml(y) for y in _coconut_case_x_9])  #85 (line in Coconut source)
        _coconut_case_x_10 = _coconut_sentinel  #86 (line in Coconut source)
        raise TypeError(f"no instance ToYaml {type(_coconut_case_x_10).__name__}: {show(_coconut_case_x_10)}")  #87 (line in Coconut source)


else:  #62 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'YamlBuilder'})  #62 (line in Coconut source)
    def toYaml(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)
        """
    toYaml :: ToYaml a => a -> YamlBuilder
    -- a node for a str, a number, a bool, None or a Maybe, a list of these, a
    --  mapping, or a list of pairs of a key and a value; or for whatever
    --  defines __toYaml__
    """  #62 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #62 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #62 (line in Coconut source)
        while True:  #62 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #62 (line in Coconut source)
            if not _coconut_match_check_0:  #70 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_0, YamlBuilder):  #70 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    x = _coconut_match_set_name_x  #70 (line in Coconut source)

                    return x  #70 (line in Coconut source)

            if not _coconut_match_check_0:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  #71 (line in Coconut source)
                    if (defines)(x, "__toYaml__"):  #71 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toYaml__"))()  #71 (line in Coconut source)
                    else:  #71 (line in Coconut source)
                        _coconut_match_check_0 = False  #71 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #72 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #72 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #72 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #72 (line in Coconut source)
                            if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                _coconut_match_check_0 = True  #72 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #72 (line in Coconut source)
                            _coconut_match_check_0 = None  #72 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    x = _coconut_match_set_name_x  #72 (line in Coconut source)

                    try:  #72 (line in Coconut source)
                        _coconut_tre_check_0 = toYaml is _coconut_recursive_func_0  #72 (line in Coconut source)
                    except _coconut.NameError:  #72 (line in Coconut source)
                        _coconut_tre_check_0 = False  #72 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #72 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #72 (line in Coconut source)
                        continue  #72 (line in Coconut source)
                    else:  #72 (line in Coconut source)
                        return _coconut_tail_call_of(toYaml)(x)  #72 (line in Coconut source)


            if not _coconut_match_check_0:  #73 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #73 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    x = _coconut_match_set_name_x  #73 (line in Coconut source)
                    if x is None or (isinstance)(x, Nothing):  #73 (line in Coconut source)

                        return null  #73 (line in Coconut source)
                    else:  #73 (line in Coconut source)
                        _coconut_match_check_0 = False  #73 (line in Coconut source)

            if not _coconut_match_check_0:  #74 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #74 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_0 = True  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)
                    x = _coconut_match_set_name_x  #74 (line in Coconut source)
                    if x is True or x is False:  #74 (line in Coconut source)

                        return _coconut_tail_call_of(bool)(x)  #74 (line in Coconut source)
                    else:  #74 (line in Coconut source)
                        _coconut_match_check_0 = False  #74 (line in Coconut source)

            if not _coconut_match_check_0:  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #75 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_6, str):  #75 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                if _coconut_match_check_0:  #75 (line in Coconut source)
                    x = _coconut_match_set_name_x  #75 (line in Coconut source)

                    return _coconut_tail_call_of(string)(x)  #75 (line in Coconut source)

            if not _coconut_match_check_0:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #76 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, (int, float, Scientific)):  #76 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    x = _coconut_match_set_name_x  #76 (line in Coconut source)

                    return _coconut_tail_call_of(scientific)(x)  #76 (line in Coconut source)

            if not _coconut_match_check_0:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, T.Mapping):  #77 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)
                    x = _coconut_match_set_name_x  #77 (line in Coconut source)

                    return _coconut_tail_call_of(mappingComplex)(  #77 (line in Coconut source)
                        [(toYaml(k), toYaml(v)) for k, v in x.items()])  #78 (line in Coconut source)

            if not _coconut_match_check_0:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #80 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_9, (list, tuple)):  #80 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    x = _coconut_match_set_name_x  #80 (line in Coconut source)
                    if x and all((_is_plain_tuple(p) and len(p) == 2 for p in x)):  #82 (line in Coconut source)

                        return _coconut_tail_call_of(mappingComplex)([(toYaml(k), toYaml(v)) for k, v in x])  #84 (line in Coconut source)
                    else:  #82 (line in Coconut source)
                        _coconut_match_check_0 = False  #80 (line in Coconut source)

            if not _coconut_match_check_0:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_10, (list, tuple)):  #85 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    x = _coconut_match_set_name_x  #85 (line in Coconut source)

                    return _coconut_tail_call_of(array)([toYaml(y) for y in x])  #85 (line in Coconut source)

            if not _coconut_match_check_0:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    x = _coconut_match_set_name_x  #86 (line in Coconut source)

                    raise TypeError(f"no instance ToYaml {type(x).__name__}: {show(x)}")  #87 (line in Coconut source)



            if not _coconut_match_check_0:  #62 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toYaml', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #62 (line in Coconut source)
            return None  #62 (line in Coconut source)

    _coconut_recursive_func_0 = toYaml  #62 (line in Coconut source)



def pair(key: str, x: T.Any) -> (_coconut.typing.Tuple[str, YamlBuilder]):  #90 (line in Coconut source)
    """
    (.=) :: ToYaml a => Text -> a -> (Text, YamlBuilder)
    """  #93 (line in Coconut source)
    return (key, toYaml(x))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #90 (line in Coconut source)


def maybeNamedMappingComplex(  #97 (line in Coconut source)
    anchor: Anchor,  #98 (line in Coconut source)
    pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[YamlBuilder, YamlBuilder])]  #99 (line in Coconut source)
    ) -> YamlBuilder:  #100 (line in Coconut source)
    """
    maybeNamedMappingComplex :: Maybe Text -> [(YamlBuilder, YamlBuilder)] -> YamlBuilder
    """  #103 (line in Coconut source)
    return YamlBuilder((  #104 (line in Coconut source)
        EventMappingStart(NoTag(), AnyMapping(), anchor),  #105 (line in Coconut source)
        *(event for key, value in pairs for event in key.events + value.events),  #106 (line in Coconut source)
        EventMappingEnd()))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedMappingComplex)  #97 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def mappingComplex(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[YamlBuilder, YamlBuilder])]) -> YamlBuilder:  #111 (line in Coconut source)
    """
    mappingComplex :: [(YamlBuilder, YamlBuilder)] -> YamlBuilder
    -- a mapping with any nodes as its keys
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedMappingComplex)(nothing, pairs)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mappingComplex)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def namedMappingComplex(name: str, pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[YamlBuilder, YamlBuilder])]) -> YamlBuilder:  #119 (line in Coconut source)
    """
    namedMappingComplex :: Text -> [(YamlBuilder, YamlBuilder)] -> YamlBuilder
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedMappingComplex)(Just(name), pairs)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedMappingComplex)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def maybeNamedMapping(anchor: Anchor, pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, YamlBuilder])]) -> YamlBuilder:  #126 (line in Coconut source)
    """
    maybeNamedMapping :: Maybe Text -> [(Text, YamlBuilder)] -> YamlBuilder
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedMappingComplex)(anchor, [(string(key), value) for key, value in pairs])  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedMapping)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def mapping(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, YamlBuilder])]) -> YamlBuilder:  #133 (line in Coconut source)
    """
    mapping :: [(Text, YamlBuilder)] -> YamlBuilder
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedMapping)(nothing, pairs)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapping)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def namedMapping(name: str, pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, YamlBuilder])]) -> YamlBuilder:  #140 (line in Coconut source)
    """
    namedMapping :: Text -> [(Text, YamlBuilder)] -> YamlBuilder
    -- with an anchor, for an alias
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedMapping)(Just(name), pairs)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedMapping)  #140 (line in Coconut source)


def maybeNamedArray(anchor: Anchor, items: _coconut.typing.Sequence[YamlBuilder]) -> YamlBuilder:  #148 (line in Coconut source)
    """
    maybeNamedArray :: Maybe Text -> [YamlBuilder] -> YamlBuilder
    """  #151 (line in Coconut source)
    return YamlBuilder((  #152 (line in Coconut source)
        EventSequenceStart(NoTag(), AnySequence(), anchor),  #153 (line in Coconut source)
        *(event for item in items for event in item.events),  #154 (line in Coconut source)
        EventSequenceEnd()))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedArray)  #148 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def array(items: _coconut.typing.Sequence[YamlBuilder]) -> YamlBuilder:  #159 (line in Coconut source)
    """
    array :: [YamlBuilder] -> YamlBuilder
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedArray)(nothing, items)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(array)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def namedArray(name: str, items: _coconut.typing.Sequence[YamlBuilder]) -> YamlBuilder:  #166 (line in Coconut source)
    """
    namedArray :: Text -> [YamlBuilder] -> YamlBuilder
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedArray)(Just(name), items)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedArray)  #166 (line in Coconut source)


def maybeNamedString(anchor: Anchor, text: str) -> YamlBuilder:  #173 (line in Coconut source)
    """
    maybeNamedString :: Maybe Text -> Text -> YamlBuilder
    """  #176 (line in Coconut source)
    return YamlBuilder((stringScalar(defaultStringStyle, anchor, text),))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedString)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def string(text: str) -> YamlBuilder:  #180 (line in Coconut source)
    """
    string :: Text -> YamlBuilder
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedString)(nothing, text)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def namedString(name: str, text: str) -> YamlBuilder:  #187 (line in Coconut source)
    """
    namedString :: Text -> Text -> YamlBuilder
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedString)(Just(name), text)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedString)  #187 (line in Coconut source)


def _plain(anchor: Maybe[str], text: str) -> YamlBuilder:  #194 (line in Coconut source)
    return YamlBuilder((EventScalar(text, NoTag(), PlainNoTag(), anchor),))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #194 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def maybeNamedScientific(anchor: Anchor, n: _coconut.typing.Union[int, float, Scientific]) -> YamlBuilder:  #198 (line in Coconut source)
    """
    maybeNamedScientific :: Maybe Text -> Scientific -> YamlBuilder
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(anchor, _written(None, "", Number(n)))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedScientific)  #198 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def scientific(n: _coconut.typing.Union[int, float, Scientific]) -> YamlBuilder:  #205 (line in Coconut source)
    """
    scientific :: Scientific -> YamlBuilder
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedScientific)(nothing, n)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scientific)  #205 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def namedScientific(name: str, n: _coconut.typing.Union[int, float, Scientific]) -> YamlBuilder:  #212 (line in Coconut source)
    """
    namedScientific :: Text -> Scientific -> YamlBuilder
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedScientific)(Just(name), n)  #216 (line in Coconut source)


#: number :: Scientific -> YamlBuilder
#: -- deprecated in Haskell, for scientific
if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedScientific)  #212 (line in Coconut source)


number = scientific  #221 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def maybeNamedBool(anchor: Anchor, b: T.Any) -> YamlBuilder:  #224 (line in Coconut source)
    """
    maybeNamedBool :: Maybe Text -> Bool -> YamlBuilder
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(anchor, "true" if b else "false")  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedBool)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def bool(b: T.Any) -> YamlBuilder:  #231 (line in Coconut source)
    """
    bool :: Bool -> YamlBuilder
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedBool)(nothing, b)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bool)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def namedBool(name: str, b: T.Any) -> YamlBuilder:  #238 (line in Coconut source)
    """
    namedBool :: Text -> Bool -> YamlBuilder
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedBool)(Just(name), b)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedBool)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def maybeNamedNull(anchor: Anchor) -> YamlBuilder:  #245 (line in Coconut source)
    """
    maybeNamedNull :: Maybe Text -> YamlBuilder
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(anchor, "null")  #249 (line in Coconut source)


#: null :: YamlBuilder
if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeNamedNull)  #245 (line in Coconut source)


null: YamlBuilder = maybeNamedNull(nothing)  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def namedNull(name: str) -> YamlBuilder:  #256 (line in Coconut source)
    """
    namedNull :: Text -> YamlBuilder
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(maybeNamedNull)(Just(name))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedNull)  #256 (line in Coconut source)


def alias(name: str) -> YamlBuilder:  #263 (line in Coconut source)
    """
    alias :: Text -> YamlBuilder
    -- the node with this name again
    """  #267 (line in Coconut source)
    return YamlBuilder((EventAlias(name),))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alias)  #263 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def toByteStringWith(options: FormatOptions, x: T.Any) -> bytes:  #271 (line in Coconut source)
    """
    toByteStringWith :: ToYaml a => FormatOptions -> a -> ByteString
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(emit(  #275 (line in Coconut source)
        options, [  #276 (line in Coconut source)
            EventStreamStart(),  #278 (line in Coconut source)
            EventDocumentStart(),  #279 (line in Coconut source)
            *toYaml(x).events,  #280 (line in Coconut source)
            EventDocumentEnd(),  #281 (line in Coconut source)
            EventStreamEnd()]  #282 (line in Coconut source)
        ).encode)()  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toByteStringWith)  #271 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def toByteString(x: T.Any) -> bytes:  #287 (line in Coconut source)
    """
    toByteString :: ToYaml a => a -> ByteString
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(toByteStringWith)(defaultFormatOptions, x)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toByteString)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def writeYamlFileWith(options: FormatOptions, path: str, x: T.Any) -> IO[Unit]:  #294 (line in Coconut source)
    """
    writeYamlFileWith :: ToYaml a => FormatOptions -> FilePath -> a -> IO ()
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(_write_file)(path, toByteStringWith(options, x))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeYamlFileWith)  #294 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def writeYamlFile(path: str, x: T.Any) -> IO[Unit]:  #301 (line in Coconut source)
    """
    writeYamlFile :: ToYaml a => FilePath -> a -> IO ()
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(writeYamlFileWith)(defaultFormatOptions, path, x)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeYamlFile)  #301 (line in Coconut source)


__all__ = [  #308 (line in Coconut source)
    "setWidth",  #309 (line in Coconut source)
    "FormatOptions",  #310 (line in Coconut source)
    "YamlBuilder",  #311 (line in Coconut source)
    "toYaml",  #312 (line in Coconut source)
    "pair",  #313 (line in Coconut source)
    "maybeNamedMappingComplex",  #314 (line in Coconut source)
    "mappingComplex",  #315 (line in Coconut source)
    "namedMappingComplex",  #316 (line in Coconut source)
    "maybeNamedMapping",  #317 (line in Coconut source)
    "mapping",  #318 (line in Coconut source)
    "namedMapping",  #319 (line in Coconut source)
    "maybeNamedArray",  #320 (line in Coconut source)
    "array",  #321 (line in Coconut source)
    "namedArray",  #322 (line in Coconut source)
    "maybeNamedString",  #323 (line in Coconut source)
    "string",  #324 (line in Coconut source)
    "namedString",  #325 (line in Coconut source)
    "maybeNamedScientific",  #326 (line in Coconut source)
    "scientific",  #327 (line in Coconut source)
    "namedScientific",  #328 (line in Coconut source)
    "number",  #329 (line in Coconut source)
    "maybeNamedBool",  #330 (line in Coconut source)
    "bool",  #331 (line in Coconut source)
    "namedBool",  #332 (line in Coconut source)
    "maybeNamedNull",  #333 (line in Coconut source)
    "null",  #334 (line in Coconut source)
    "namedNull",  #335 (line in Coconut source)
    "alias",  #336 (line in Coconut source)
    "toByteStringWith",  #337 (line in Coconut source)
    "toByteString",  #338 (line in Coconut source)
    "writeYamlFileWith",  #339 (line in Coconut source)
    "writeYamlFile"]  #340 (line in Coconut source)
